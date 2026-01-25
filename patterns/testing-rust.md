# Rust Testing

> Rust-specific patterns for [testing.md]. Assumes cargo test, proptest/quickcheck.

## Tools

| Purpose | Crate | Notes |
|---------|-------|-------|
| Runner | `cargo test` | Built-in |
| Property | `proptest` | Preferred over quickcheck |
| Snapshot | `insta` | Only for large generated output |
| Mocking | `mockall` | Only for four allowed cases in testing.md |
| Async | `tokio::test` | For async tests |

## Result Assertions

`unwrap()` OK in tests, but prefer explicit assertions for clarity.

```
#[test]
fn parse_user_valid_returns_ok() {
    let result = parse_user(VALID_JSON);
    assert!(result.is_ok());
    let user = result.unwrap();
    assert_eq!(user.id, "123");
}

#[test]
fn parse_user_invalid_returns_parse_error() {
    let result = parse_user(INVALID_JSON);
    assert!(result.is_err());
    assert!(matches!(result.unwrap_err(), ParseError::InvalidFormat(_)));
}

// Helper for cleaner assertions
fn assert_ok<T, E: std::fmt::Debug>(result: Result<T, E>) -> T {
    assert!(result.is_ok(), "expected Ok, got Err({:?})", result.unwrap_err());
    result.unwrap()
}

fn assert_err<T: std::fmt::Debug, E>(result: Result<T, E>) -> E {
    assert!(result.is_err(), "expected Err, got Ok({:?})", result.unwrap());
    result.unwrap_err()
}
```

## Typed Fakes via Traits

Define port as trait. Implement fake for tests.

```
// Port
trait OrderRepo: Send + Sync {
    fn save(&self, order: &Order) -> Result<(), RepoError>;
    fn find_by_id(&self, id: &OrderId) -> Option<Order>;
}

// Fake
struct FakeOrderRepo {
    store: std::sync::Mutex<HashMap<OrderId, Order>>,
}

impl FakeOrderRepo {
    fn new() -> Self {
        Self { store: Mutex::new(HashMap::new()) }
    }
}

impl OrderRepo for FakeOrderRepo {
    fn save(&self, order: &Order) -> Result<(), RepoError> {
        self.store.lock().unwrap().insert(order.id.clone(), order.clone());
        Ok(())
    }
    
    fn find_by_id(&self, id: &OrderId) -> Option<Order> {
        self.store.lock().unwrap().get(id).cloned()
    }
}
```

## Contract Tests

Macro or function generates shared suite for all impls.

```
// Shared contract
macro_rules! order_repo_contract {
    ($setup:expr) => {
        #[test]
        fn save_then_find_returns_saved() {
            let repo = $setup();
            let order = build_order();
            repo.save(&order).unwrap();
            let found = repo.find_by_id(&order.id);
            assert_eq!(found, Some(order));
        }

        #[test]
        fn find_missing_returns_none() {
            let repo = $setup();
            let found = repo.find_by_id(&OrderId::new("nonexistent"));
            assert!(found.is_none());
        }
    };
}

// repo/fake.rs
mod tests {
    use super::*;
    order_repo_contract!(FakeOrderRepo::new);
}

// repo/postgres.rs (integration test)
#[cfg(test)]
mod integration_tests {
    use super::*;
    order_repo_contract!(|| create_test_postgres_repo());
}
```

## Property Testing (proptest)

```
use proptest::prelude::*;

proptest! {
    #[test]
    fn serialize_parse_roundtrip(amount in 0i64..1_000_000) {
        let money = Money::from_cents(amount);
        let serialized = money.serialize();
        let parsed = Money::parse(&serialized).unwrap();
        prop_assert_eq!(money, parsed);
    }

    #[test]
    fn add_is_commutative(a in 0i64..1_000_000, b in 0i64..1_000_000) {
        let money_a = Money::from_cents(a);
        let money_b = Money::from_cents(b);
        prop_assert_eq!(money_a.add(&money_b), money_b.add(&money_a));
    }
}
```

## Custom Strategies

```
// test_utils/arbitrary.rs
use proptest::prelude::*;

pub fn money_strategy() -> impl Strategy<Value = Money> {
    (0i64..1_000_000).prop_map(Money::from_cents)
}

pub fn order_item_strategy() -> impl Strategy<Value = OrderItem> {
    (
        "[a-zA-Z0-9]{1,20}",  // sku
        1usize..100,          // quantity
        money_strategy(),     // price
    ).prop_map(|(sku, qty, price)| OrderItem { sku, quantity: qty, price })
}

pub fn order_strategy() -> impl Strategy<Value = Order> {
    (
        "[a-f0-9]{8}",
        prop::collection::vec(order_item_strategy(), 1..10),
    ).prop_map(|(id, items)| Order { id: OrderId::new(&id), items, status: Status::Draft })
}
```

## Injecting Dependencies

```
// Clock trait
trait Clock: Send + Sync {
    fn now(&self) -> DateTime<Utc>;
}

struct SystemClock;
impl Clock for SystemClock {
    fn now(&self) -> DateTime<Utc> { Utc::now() }
}

struct FixedClock(DateTime<Utc>);
impl Clock for FixedClock {
    fn now(&self) -> DateTime<Utc> { self.0 }
}

// Usage
fn is_expired(clock: &dyn Clock, order: &Order) -> bool {
    order.expires_at < clock.now()
}

#[test]
fn is_expired_past_date_returns_true() {
    let clock = FixedClock(Utc.with_ymd_and_hms(2025, 1, 1, 0, 0, 0).unwrap());
    let order = build_order_with_expiry(Utc.with_ymd_and_hms(2024, 12, 31, 0, 0, 0).unwrap());
    assert!(is_expired(&clock, &order));
}
```

## Builders

```
// test_utils/builders.rs
pub fn build_order() -> Order {
    Order {
        id: OrderId::new("order-1"),
        customer_id: CustomerId::new("cust-1"),
        items: vec![build_order_item()],
        status: Status::Draft,
    }
}

pub fn build_order_with(f: impl FnOnce(&mut Order)) -> Order {
    let mut order = build_order();
    f(&mut order);
    order
}

// Usage
#[test]
fn submit_draft_changes_status() {
    let order = build_order_with(|o| o.status = Status::Draft);
    let result = submit(order);
    assert_eq!(result.status, Status::Submitted);
}
```

## Test Module Organization

```
// src/orders/domain.rs
#[cfg(test)]
mod tests {
    use super::*;
    
    #[test]
    fn add_item_to_draft_succeeds() { ... }
}

// tests/integration/orders.rs (separate binary)
#[test]
fn postgres_repo_saves_and_retrieves() { ... }
```

- Unit tests: `#[cfg(test)] mod tests` in same file
- Integration tests: `tests/` directory
- Shared test utils: `src/test_utils.rs` with `#[cfg(test)]`

## Async Tests

```
#[tokio::test]
async fn fetch_user_returns_user() {
    let repo = FakeUserRepo::new();
    repo.save(&build_user()).await.unwrap();
    
    let result = fetch_user(&repo, &UserId::new("user-1")).await;
    assert!(result.is_ok());
}
```

## Anti-Patterns

```
// BAD — unwrap in library code
pub fn process(input: &str) -> Output {
    parse(input).unwrap()  // panics on invalid input
}

// BAD — Box<dyn Trait> when impl Trait works
fn get_repo() -> Box<dyn OrderRepo> { ... }

// BAD — catch-all hiding variants
match status {
    Status::Active => handle_active(),
    _ => handle_other(),  // silently ignores new variants
}

// BAD — clone to avoid borrow checker instead of fixing design
let data = self.data.clone();
process(&data);
```

## Checklist

- [ ] `assert_ok`/`assert_err` helpers for Result
- [ ] Fakes implement port traits
- [ ] Contract macro/fn shared across impls
- [ ] `proptest` strategies for domain types
- [ ] Time/randomness via injected traits
- [ ] Builders for test data
- [ ] Unit tests in `#[cfg(test)] mod tests`
- [ ] Integration tests in `tests/`
- [ ] No `unwrap()` in non-test code
- [ ] `impl Trait` over `Box<dyn Trait>` in fakes
