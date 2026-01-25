# TypeScript Patterns

> TypeScript-specific implementation choices for [Tom's Clean Code]. Assumes standard ESLint + strict tsconfig.

## Module Structure

Organize by feature. Inside each feature:
- `domain.ts` — types, discriminated unions, invariants
- `logic.ts` — pure business logic (no IO)
- `io.ts` / `adapter.ts` — HTTP, DB, filesystem (imperative shell)

Named exports over default (exception: framework conventions).

## Language Choices

Beyond linting — semantic and style preferences.

### Optionals
- `?.` over `&&` chains
- `??` for null/undefined defaults
- `||` only when falsy-inclusive default intended

### Syntax
- Arrow functions over `function` declarations
- Implicit return for single expressions
- Destructure when accessing 2+ properties from same object
- Spread over `Object.assign`
- `as const` for static config and lookup tables

## Function Style

- Uncurried by default: `(a, b) => result`
- Curry when reused partially: `(deps) => (data) => result`
- Curry when increeases readabilty or testability.

## Error Handling

- **neverthrow** for `Result<T, E>` — no custom types, no `throw` in domain
- `map`, `mapErr`, `andThen` for railway composition
- Convert throws to Result at IO boundary:
```
const safeFetch = (url: string) =>
  ResultAsync.fromPromise(fetch(url).then(r => r.json()), toNetworkError);
```
- No `try/catch` in domain logic — only at outermost IO shell and only if unavoidable

## Async

Async boundaries hide event loop ticks. Bugs come from what happens between awaits.

### Rules
- **Fetch then process**: async for IO, then sync pure logic
- **No mutation between awaits** — race condition source
- **No branching inside async chains** — control flow unclear across ticks
- **No scattered side effects** — timing becomes unpredictable

### Anti-patterns
```
// BAD — mutation, branching, try/catch per await
let count = 0;
try { var user = await fetchUser(); count++; } catch (e) { log(e); }
try {
  if (user.isAdmin) { await doAdminThing(); count++; }
  else { await doUserThing(); }
} catch (e) { log(e); }
try { await finalize(); count++; } catch (e) { log(e); }

// GOOD — parallel fetch, pure logic, single boundary
const [user, posts] = await Promise.all([fetchUser(id), fetchPosts(id)]);
return processUserWithPosts(user, posts);
```

### Principle
Async is for **IO at boundaries**. Logic stays sync and pure. If you're awaiting inside conditionals or mutating between awaits, restructure.

## Immutability

- Spread for updates, including nested:
```
const updated = { ...user, address: { ...user.address, city: 'NYC' } };
```
- `readonly` on type properties, `Readonly<T>`, `ReadonlyArray<T>` 
- Array updates via spread/methods, not index assignment

## Iteration

- Array methods over loops: `map`, `filter`, `reduce`, `flatMap`, `find`, `some`, `every`
- `flatMap` for nested transforms
- `for...of await` only when order/back-pressure required
- Chain to end — no intermediate variables
- Tree recursion:
```
const findNode = (tree: TreeNode, id: string): TreeNode | null =>
  tree.id === id ? tree : tree.children.map(c => findNode(c, id)).find(Boolean) ?? null;
```

## Control Flow

- Guard clauses over nesting
- Lookup tables for tag-based dispatch:
```
const handlers: Record<Status, (v: Value) => Value> = { ... } as const;
```
- `ts-pattern` for complex unions

## Type System

- `type` + discriminated unions over classes
- Type guards for runtime validation

## Composition

- Inline pipe — no FP library for simple cases:
```
const pipe = <T>(value: T, ...fns: Array<(a: T) => T>): T =>
  fns.reduce((acc, fn) => fn(acc), value);
```

## Libraries

| Status | Library | Use Case |
|--------|---------|----------|
| ✅ Required | `neverthrow` | Result/Option |
| ✅ Approved | `ts-pattern` | Matching & complex unions |
| ✅ Approved | `date-fns` | Date math & format |
| ✅ Approved | `Remeda` | Multiple helpers simplify |
| ✅ Approved | `Kysely` | Complex SQL |
| ❌ Banned | ORMs, `fp-ts`, `Ramda` DI containers | |

Inline first. Add dependency only when it materially improves readability/safety.

## Classes

When framework forces: thin wrapper delegating to pure functions.

## Checklist

- [ ] Module structure: `domain.ts`, `logic.ts`, `io.ts`
- [ ] Named exports
- [ ] Arrow functions, implicit return for single expressions
- [ ] `?.` and `??` for optionals
- [ ] `neverthrow` for fallible operations
- [ ] No `throw` or `try/catch` in domain
- [ ] No mutation between awaits
- [ ] No branching inside async chains
- [ ] Fetch then process (async → pure)
- [ ] Spread for updates
- [ ] Array methods over loops
- [ ] Inline helpers before deps
