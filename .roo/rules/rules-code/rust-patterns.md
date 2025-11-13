# Rust FP Patterns

> Rust-specific FP implementation rules for Code mode

## Error Handling

**Result<T, E>**: Use built-in Result/Option types, never panic in libraries

```rust
const parse_user = (data: &str) -> Result<User, ParseError> {
    let value: Value = serde_json::from_str(data)?;
    let id = value.get("id")
        .and_then(|v| v.as_str())
        .ok_or(ParseError::MissingField("id"))?;
    Ok(User { id: id.to_string() })
};
```

**? Operator**: Always use `?` for error propagation instead of manual matching

**anyhow vs thiserror**:
- `anyhow::Result` for applications (quick error handling with `.context()`)
- `thiserror` for libraries (detailed error types with `#[derive(Error)]`)

```rust
// Application
use anyhow::{Context, Result};
const load_config = (path: &str) -> Result<Config> {
    let content = std::fs::read_to_string(path)
        .context("Failed to read config")?;
    Ok(toml::from_str(&content)?)
};

// Library
use thiserror::Error;
#[derive(Error, Debug)]
pub enum UserError {
    #[error("User not found: {0}")]
    NotFound(String),
    #[error("Database error")]
    Database(#[from] sqlx::Error),
}
```

**Option Combinators**: Use `map`, `and_then`, `or_else` instead of explicit matching

```rust
const get_email = (user: Option<User>) -> String {
    user.map(|u| u.email).unwrap_or_default()
};

const get_user_email = (id: &str) -> Option<String> {
    find_user(id).and_then(|user| user.email)
};
```

**unwrap Rules**:
- ✅ OK in tests and `main()` with `.expect("message")`
- ❌ NEVER in library code

## Iterators

**Prefer Iterators Over Loops**: Rust iterators are zero-cost abstractions

```rust
// Use iterator chains
const double_evens = (numbers: &[i32]) -> Vec<i32> {
    numbers.iter()
        .filter(|&&n| n % 2 == 0)
        .map(|&n| n * 2)
        .collect()
};

// Common methods
users.iter().filter(|u| u.is_active)    // Select
users.iter().map(|u| &u.email)          // Transform
users.iter().find(|u| u.role == Admin)  // First match
users.iter().any(|u| u.is_admin)        // Any match
users.iter().all(|u| u.is_valid)        // All match
numbers.iter().sum()                     // Aggregate
```

**filter_map**: Combine filter + map in single operation

```rust
const parse_numbers = (strings: &[String]) -> Vec<i32> {
    strings.iter()
        .filter_map(|s| s.parse::<i32>().ok())
        .collect()
};
```

**Avoid Collecting Unnecessarily**: Keep iterator chains, don't break into intermediate collections

**IntoIterator**: Accept `impl IntoIterator` for generic functions

```rust
const sum_items = (numbers: impl IntoIterator<Item = i32>) -> i32 {
    numbers.into_iter().sum()
};
```

**Recursion**: OK for tree structures, use iterative with explicit stack for deep recursion

```rust
const find_node = (tree: &TreeNode, id: &str) -> Option<&TreeNode> {
    if tree.id == id { return Some(tree); }
    tree.children.iter().find_map(|child| find_node(child, id))
};
```

## Immutability

**Default Immutable**: Variables immutable by default, only use `mut` when necessary

```rust
// Prefer immutable
const process_user = (user: User) -> User {
    let updated_name = user.name.to_uppercase();
    User { name: updated_name, ..user }
};

// Avoid mut when iterators work
const sum = (numbers: &[i32]) -> i32 {
    numbers.iter().sum()  // Better than mut accumulator
};
```

**Struct Update Syntax**: Create new instances with `..` syntax

```rust
const update_email = (user: User, email: String) -> User {
    User { email, updated_at: Utc::now(), ..user }
};
```

## Pattern Matching

**match**: Use for exhaustive handling instead of if-else chains

```rust
const get_message = (status: Status) -> &'static str {
    match status {
        Status::Pending => "Waiting",
        Status::Processing => "In progress",
        Status::Completed => "Done",
        Status::Failed => "Error",
    }
};
```

**if let**: Use for single pattern matching

```rust
const process = (result: Result<User, Error>) {
    if let Ok(user) = result {
        println!("User: {}", user.name);
    }
};
```

**Destructuring**: Extract values in function signatures

```rust
const get_coordinates = ((x, y): (f64, f64)) -> String {
    format!("({}, {})", x, y)
};
```

## Function Composition

**Closures**: First-class, use for mapping/filtering

```rust
const process = (numbers: &[i32]) -> Vec<i32> {
    numbers.iter()
        .filter(|&&n| n > 0)
        .map(|&n| n * 2)
        .collect()
};

// Capture environment
const create_adder = (x: i32) -> impl Fn(i32) -> i32 {
    move |y| x + y
};
```

**impl Trait**: Return `impl Trait` instead of boxing

```rust
const make_multiplier = (factor: i32) -> impl Fn(i32) -> i32 {
    move |x| x * factor
};

const get_active_users = (users: &[User]) -> impl Iterator<Item = &User> {
    users.iter().filter(|u| u.is_active)
};
```

## Type Safety

**Newtype Pattern**: Wrap primitives for type safety

```rust
#[derive(Debug, Clone, PartialEq)]
pub struct UserId(String);

#[derive(Debug, Clone, PartialEq)]
pub struct Email(String);

const create_user = (id: UserId, email: Email) -> User {
    User { id, email }
};
```

**Type Aliases**: Make complex types readable

```rust
type Result<T> = std::result::Result<T, Error>;
type UserMap = HashMap<UserId, User>;
```

## Checklist

- ✅ All fallible operations return `Result<T, E>`
- ✅ Use `?` operator for error propagation
- ✅ `anyhow` in apps, `thiserror` in libs
- ✅ No `unwrap()`/`expect()` in library code
- ✅ Iterators over `for` loops
- ✅ Use `filter_map`, `and_then`, `or_else`
- ✅ Immutable by default (minimal `mut`)
- ✅ Struct update syntax for updates
- ✅ Pattern matching for exhaustive handling
- ✅ Closures for small functions
- ✅ `impl Trait` instead of boxing
- ✅ Newtype pattern for domain types
- ✅ No unnecessary collections
