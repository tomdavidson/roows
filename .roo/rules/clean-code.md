
# Clean Code Rules

> "Clean code can be read and enhanced by a developer other than its original author." — Uncle Bob

Uncle Bob, but now improved with Functional Programming!


## Core Principles

1. **Boy Scout Rule**: Leave code cleaner than you found it
2. **KISS**: Reduce complexity wherever possible
3. **DRY**: Single source of truth for all knowledge
4. **Find Root Cause**: Fix sources, not symptoms
5. **Follow Conventions**: Consistency is paramount
6. **Readability Over Cleverness**: Prefer clear over clever
7. **Pure Functions**: No side effects, same input = same output
8. **Immutability**: Data never changes, create new instead
9. **Composition**: Build complexity from simple functions
10. **Explicit Errors**: Use Result/Option types, never exceptions

## Naming

**Descriptive Names**: Reveal intent without comments
**Searchable**: No single letters or magic numbers
**Pronounceable**: Facilitates discussion
**No Encodings**: No Hungarian notation or type prefixes
**Types = Nouns**: `User`, `ValidationResult`
**Functions = Verbs**: `validateUser`, `transformData`
**One Word Per Concept**: Pick `get`, `fetch`, or `retrieve` - not all three
**Positive Conditionals**: `isActive` over `isNotInactive`

## Functions

**Small**: 5-20 lines max
**Do One Thing**: Single responsibility only
**One Abstraction Level**: Don't mix high/low level logic
**Pure Only**: No side effects - referentially transparent
**Few Arguments**: 0-2 ideal, 3+ use data structure
**No Flags**: Split into separate functions
**Return New Data**: Never mutate parameters
**Explicit Errors**: Result/Option types, never try/catch

```
// Pure function example
function processUser(user: User, config: Config): Result<ProcessedUser, Error> {
  return pipe(
    validateUser,
    enrichWithConfig(config),
    formatOutput
  )(user);
}
```

## FP Patterns

**Higher-Order Functions**: Accept/return functions
```
const compose = <A, B, C>(f: (b: B) => C, g: (a: A) => B) => (a: A) => f(g(a));
```

**Declarative Iteration**: Use map/filter/reduce over loops
```
items.filter(isActive).map(transform).reduce(aggregate, initial);
```

**Function Composition**: Chain transformations
```
const process = pipe(validate, enrich, format, save);
```

**Pattern Matching**: Function maps over switch/case
```
const handlers = { add: (a, b) => a + b, sub: (a, b) => a - b } as const;
const calculate = (op: keyof typeof handlers, a: number, b: number) => handlers[op](a, b);
```

**Immutable Operations**: Spread/copy, never mutate
```
const updated = { ...user, age: 30 };
const extended = [...items, newItem];
```

**No Null**: Use Option types
```
type Option<T> = { some: true; value: T } | { some: false };
```

**Algebraic Data Types**: Model state with unions
```
type State<T, E> = 
  | { status: 'loading' }
  | { status: 'success'; data: T }
  | { status: 'error'; error: E };
```

**Referential Transparency**: Replace function call with result without changing behavior
```
// Can replace getTotal() with 6 anywhere[1][2][3]
const getTotal = (nums: number[]) => nums.reduce((a, b) => a + b, 0);
```

## Data

**Immutable by Default**: Use `readonly` and `const`
```
type User = { readonly id: string; readonly name: string };
```

**Separate Data from Behavior**: Pure data + pure functions
```
type User = { readonly name: string };
const greet = (user: User) => `Hello, ${user.name}`;
```

**Avoid Classes**: Use only when forced by framework/legacy
```
// Prefer: type User = { readonly name: string };
// Over:   class User { constructor(public name: string) {} }
```

## Error Handling

**Result Types**: Make all errors explicit in type signature
```
type Result<T, E> = { ok: true; value: T } | { ok: false; error: E };
```

**Never throw/catch**: All error paths in return type
**Never return null**: Use Option for absence
**Chain operations**: Map/flatMap over nested conditionals

## Structure

**Vertical**: Caller above callee, related code close, blank lines separate concepts
**Horizontal**: 80-120 char lines max
**Downward**: Top-to-bottom narrative flow
**Dependencies Explicit**: Pass as function parameters, no DI frameworks

## Comments

**Why not What**: Code explains what, comments explain why
**Sparse**: Self-documenting code preferred
**No Commented Code**: Delete it, version control remembers
**Acceptable**: Legal notices, regex explanations, TODOs with tickets, API docs

## Testing

**F.I.R.S.T**: Fast, Independent, Repeatable, Self-validating, Timely
**One Assert/Concept**: Single verification per test
**Test Pure Functions**: No mocking needed for pure functions
**Arrange-Act-Assert**: Clear test structure

## Code Smells

**Avoid**: Mutable state, side effects, null returns, try/catch, class hierarchies, shared state, loops (use map/filter), switch statements (use pattern matching), flag arguments, deep nesting, long functions

## Checklist

- ✅ Pure functions (referentially transparent)
- ✅ Immutable data (const/readonly)
- ✅ Result/Option error handling
- ✅ No nulls
- ✅ map/filter/reduce over loops
- ✅ Pattern matching over switch
- ✅ Function composition used
- ✅ Small functions (5-20 lines)
- ✅ Descriptive names
- ✅ No magic numbers
- ✅ Comments explain why
- ✅ Tests are fast and independent
- ✅ No classes (unless forced)
- ✅ Dependencies explicit

## Goal

Clean functional code reads like prose. Functions are predictable, data immutable, errors explicit. Other developers understand your code without reasoning about hidden state or side effects.
