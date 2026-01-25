# TypeScript Testing

> TypeScript-specific patterns for [testing.md]. Assumes bun, neverthrow, fast-check.

## Tools

| Purpose | Tool | Fallback |
|---------|------|----------|
| Runner | bun/deno/node builtin | Vitest |
| Property | fast-check | — |
| HTTP Contract | Pact | Only when owning both sides |
| BDD | vitest-cucumber | Only if gherkin exists from specs |

## Result Assertions

Assert rail before unwrap. Works for `Result` and `ResultAsync` (just `await` first).

```
// test/helpers.ts
export const expectOk = <T, E>(result: Result<T, E>): T => {
  expect(result.isOk()).toBe(true);
  return result._unsafeUnwrap();
};

export const expectErr = <T, E>(result: Result<T, E>): E => {
  expect(result.isErr()).toBe(true);
  return result._unsafeUnwrapErr();
};

// Usage
const user = expectOk(parseUser(validJson));
const error = expectErr(await fetchUser(invalidId));
expect(error).toEqual({ type: "NotFound", id: invalidId });
```

## Typed Fakes

Fakes satisfy port interface. Compiler enforces contract.

```
type OrderRepo = {
  save: (order: Order) => Promise<Result<void, RepoError>>;
  findById: (id: OrderId) => Promise<Option<Order>>;
};

const createFakeOrderRepo = (): OrderRepo => {
  const store = new Map<OrderId, Order>();
  return {
    save: async (order) => { store.set(order.id, order); return ok(undefined); },
    findById: async (id) => store.has(id) ? some(store.get(id)!) : none,
  };
};
```

## Contract Suite

```
export const orderRepoContract = (
  name: string,
  setup: () => Promise<{ repo: OrderRepo; teardown: () => Promise<void> }>
) => {
  describe(`OrderRepo: ${name}`, () => {
    let repo: OrderRepo, teardown: () => Promise<void>;
    beforeEach(async () => ({ repo, teardown } = await setup()));
    afterEach(async () => await teardown());

    test("save then find returns saved", async () => {
      const order = buildOrder();
      expectOk(await repo.save(order));
      expect((await repo.findById(order.id))._unsafeUnwrap()).toEqual(order);
    });
  });
};

// repo.spec.ts
orderRepoContract("Fake", async () => ({ repo: createFakeOrderRepo(), teardown: async () => {} }));

// repo.integration.spec.ts
orderRepoContract("Postgres", async () => ({
  repo: createPostgresOrderRepo(testDb),
  teardown: () => testDb.truncate("orders"),
}));
```

## Arbitraries

Typed arbitraries in `test/arbitraries.ts`.

```
export const moneyArb = fc.integer({ min: 0, max: 1_000_000 }).map(money);

export const orderItemArb = fc.record({
  sku: fc.string({ minLength: 1, maxLength: 20 }),
  quantity: fc.integer({ min: 1, max: 100 }),
  price: moneyArb,
});

// Usage
test("serialize/parse roundtrips", () => {
  fc.assert(fc.property(moneyArb, (m) => 
    parseMoney(serializeMoney(m))._unsafeUnwrap().equals(m)
  ));
});
```

## Injecting Dependencies

```
type Clock = { now: () => Date };
const fixedClock = (d: Date): Clock => ({ now: () => d });

test("isExpired_pastDate_returnsTrue", () => {
  const clock = fixedClock(new Date("2025-01-01"));
  const order = buildOrder({ expiresAt: new Date("2024-12-31") });
  expect(isExpired(clock)(order)).toBe(true);
});
```

## Builders

```
// test/builders.ts
export const buildOrder = (overrides: Partial<Order> = {}): Order => ({
  id: "order-1" as OrderId,
  customerId: "cust-1" as CustomerId,
  items: [buildOrderItem()],
  status: { type: "draft" },
  ...overrides,
});
```

## Anti-Patterns

```
// BAD — unwrap without rail check
const user = result._unsafeUnwrap();

// BAD — any escape
const user = { id: "1" } as any;

// BAD — untyped fake
const repo = { find: async () => user };

// BAD — async without await
test("fetches", () => { fetchUser(id).then(r => expect(r.isOk())); });
```

## Checklist

- [ ] `expectOk`/`expectErr` helpers for Result
- [ ] Fakes type-checked against port
- [ ] Contract suite shared: fake `.spec.ts`, real `.integration.spec.ts`
- [ ] Typed arbitraries in `test/arbitraries.ts`
- [ ] Builders in `test/builders.ts`
- [ ] No `any` or type escapes
- [ ] No unwrap without rail assertion
- [ ] Async tests always `await`
