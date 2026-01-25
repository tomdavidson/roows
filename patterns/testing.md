# Testing

Complements `toms-clean-code.md` and `toms-clean-arch.md`. Scope: local development.

## When to Write Which Test

| Trigger | Test Type |
|---------|-----------|
| New feature/user story | Acceptance test |
| Function has conditional logic or business rule | Unit test |
| Function has invariant over large input space | Property test |
| Port interface with fake + real impl | Contract test |
| IO adapter (DB, HTTP, filesystem) | Integration test |
| Parser, validator, deserializer | Fuzz test |

**Skip tests for:** trivial mappings, pass-through glue, code with no conditionals already covered by acceptance test.

## Test File Naming

```
[module].spec.ts              # Fast — runs in watch mode
[module].integration.spec.ts  # Slow — runs pre-push, touches real IO
```

Tests co-locate with source. No `__tests__/` directories. Watch mode budget: <5 seconds total.

| Test Type | `.spec` (fast) | `.integration.spec` (slow) |
|-----------|----------------|----------------------------|
| Unit, Property, Acceptance (fakes), Contract (fake) | ✓ | |
| Acceptance (real deps), Contract (real), Integration, Fuzz | | ✓ |

## Test Structure

### Acceptance Test
```
test "[user-visible outcome]"
  setup: preconditions
  action: call entry point (use case, handler)
  assert: observable outcome
```
One per feature. Uses fakes in `.spec`, real deps in `.integration.spec`.

### Unit Test
```
test "[function_name]_[condition]_[expected]"
  input → function → assert result
```
One assertion per test. No IO, no shared state.

### Property Test
```
test "[invariant statement]"
  forall generated inputs: assert invariant holds
```
Invariants: roundtrip, idempotent, commutative, preserved-after-transform.

### Contract Test
```
suite "[PortName] contract"
  shared tests run against [FakeImpl, RealImpl]
```
Guarantees fake matches real behavior.

### Integration Test
```
test "[Adapter] [operation] [scenario]"
  setup real dep → action → assert state → teardown
```

## Test Doubles

**Default: Fake** — working in-memory implementation of port interface.

**Stub:** Simple dependency, no behavior verification needed.

**Mock:** Almost never. Only when:
1. Injected time/randomness/UUID
2. Fire-and-forget side effect with no queryable state
3. Vendor SDK with prohibitive fake cost
4. Legacy code (temporary)

## Why Fakes Over Mocks

Mocks verify implementation, not behavior:
- Couple tests to internal structure
- Pass when code is broken, fail when code is correct
- Require maintenance on refactor
- Give false confidence

Fakes verify behavior through execution. Contract tests ensure fakes match real.

**Never mock:** database, domain logic, HTTP clients, anything with a fake available.

## HTTP Dependencies

| Dependency | Approach |
|------------|----------|
| Internal service (own both sides) | Contract test (e.g., Pact) |
| Internal service (others own) | Fake from their contract/schema |
| External API | Adapter + typed fake |

Wrap HTTP in adapter interface. Fake the adapter, not the HTTP client.

## Database Tests

- Each test owns its data — no shared seeds
- Truncate or transaction rollback per test
- Builders create test data, not fixtures
- Containers for CI (testcontainers, docker-compose)

```
// BAD — shared state
beforeAll(() => seedUsers())

// GOOD — test owns data  
test: save(buildUser()) → find → assert
```

## Async Tests

Never poll or sleep-wait. If you need to wait:
- **Event-based:** Return promise that resolves on completion
- **State-based:** Expose observable/callback
- **Retry needed:** Indicates design flaw — fix the coupling

```
// BAD
sleep(100ms) → assert state

// GOOD
await operationCompleted() → assert
```

## Snapshots

Use only for:
- Large generated output where manual assertion impractical
- Regression detection on stable structures

Never for:
- Domain objects (use equality)
- API responses (assert specific fields)
- "I don't know what to assert"

## E2E Tests

Minimal or none. E2E tests:
- Slow, flaky, expensive to maintain
- Test too much — failures hard to diagnose
- Duplicate coverage from unit + contract + integration
- False confidence — pass in CI, fail in production

If org requires: limit to 1-2 critical smoke tests post-deploy. Never in watch mode.

## Flaky Tests

Flaky test = broken test. Response:
1. Quarantine immediately (skip or separate suite)
2. Fix root cause (shared state, timing, external dep)
3. Never retry-until-pass as solution

## Test Data Builders

Create minimal valid objects. Override only what matters for test.

```
buildOrder({ status: "draft" })  // other fields have safe defaults
```

Place builders in shared test utilities. Reuse across tests.

## Anti-Patterns

| Don't | Do Instead |
|-------|------------|
| Mock the database | Container or in-memory |
| Mock domain logic | Fakes with contract tests |
| Mock HTTP client directly | Adapter + fake |
| Assert call counts | Assert return value or state |
| Shared test seeds | Each test owns its data |
| Sleep/poll waits | Event-based completion |
| Snapshot domain objects | Equality assertions |
| Giant integration test | Acceptance + targeted units |
| Retry flaky tests | Fix root cause |

## Checklist

- [ ] Acceptance test defines "done"
- [ ] Unit tests cover non-trivial domain logic
- [ ] Property tests for invariants
- [ ] Ports have contract suites (fake + real)
- [ ] Fakes pass same contract as real impls
- [ ] No mocks except four allowed cases
- [ ] HTTP deps wrapped in adapter, faked in tests
- [ ] Database tests own their data
- [ ] No sleep/poll waits
- [ ] No snapshots for domain objects
- [ ] All `.spec` tests < 5 seconds
- [ ] Flaky tests quarantined and fixed