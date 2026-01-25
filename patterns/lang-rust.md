# Rust Patterns

> Rust-specific implementation choices for [Tom's Clean Code]. Specifies preferred approach when Rust allows multiple.

## Error Handling
- `anyhow` in apps, `thiserror` in libs
- No `unwrap()`/`expect()` in library code (tests/`main()` OK)
- Combinators (`map`, `and_then`, `ok_or`) over explicit `match` for transformation
- `?` for propagation, `match` only when handling variants differently

## Iteration
- Iterator chains over `for` loops (declarative iteration)
- `filter_map` over `.filter().map()` when filtering and transforming
- Chain to end, `collect()` only once (no intermediate collections)
- `impl IntoIterator<Item = T>` for flexible function inputs

## Immutability
- Struct update syntax (`..old`) over field-by-field mutation
- Return new values from functions, avoid `&mut self` when practical
- Scope `mut` tightly when required—don't let it leak

## Pattern Matching
- `match` over if-else chains (exhaustive, compiler-checked)
- `let else` for guard clauses on Option/Result
- No `_ =>` catch-all unless explicitly ignoring future variants
- Destructure in function signatures when clearer

## Type Safety
- Newtype for domain primitives (`UserId`, `Email`—prevents mixing)
- `impl Trait` over `Box<dyn Trait>` when trait object not required

## Checklist
- [ ] `anyhow` in bins, `thiserror` in libs
- [ ] No `unwrap()` in library code
- [ ] Combinators over match for Result/Option transforms
- [ ] Iterator chains over `for` loops
- [ ] `collect()` only at chain end
- [ ] Struct update syntax for modifications
- [ ] `let else` for early returns
- [ ] Newtype for domain IDs and validated strings
- [ ] `impl Trait` over boxing where possible
- [ ] No silent `_ =>` catch-all
