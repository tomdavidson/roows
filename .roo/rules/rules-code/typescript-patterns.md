# TypeScript FP Patterns

> TypeScript-specific FP implementation rules for Code mode

## Type System

**Strict Mode**: Always enable strict TypeScript configuration
**readonly**: Use `readonly` for immutable properties and `Readonly<T>` utility type
**as const**: Create deeply immutable objects with `as const` assertions
**Discriminated Unions**: Model state explicitly with tagged unions

```typescript
type State<T, E> = 
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: T }
  | { status: 'error'; error: E };
```

## Control Flow - No Loops

**Never use**: `for`, `while`, `do-while`, `for...of`
**Always use**: `map`, `filter`, `reduce`, `flatMap`, `find`, `some`, `every`

```typescript
// Replace loops with array methods
const doubled = numbers.map(n => n * 2);
const sum = numbers.reduce((acc, n) => acc + n, 0);
const activeAdults = users.filter(u => u.isActive && u.age >= 18);

// Recursion for complex iteration
const findNode = (tree: TreeNode, id: string): TreeNode | null =>
  tree.id === id ? tree : 
    tree.children.find_map(child => findNode(child, id)) ?? null;
```

## Error Handling - No Exceptions

**Result Type**: Never throw, always return Result

```typescript
type Result<T, E extends Error = Error> = 
  | { ok: true; value: T }
  | { ok: false; error: E };

const Ok = <T>(value: T): Result<T, never> => ({ ok: true, value });
const Err = <E extends Error>(error: E): Result<never, E> => ({ ok: false, error });

// Combinators
const map = <T, U, E extends Error>(result: Result<T, E>, fn: (value: T) => U): Result<U, E> => 
  result.ok ? Ok(fn(result.value)) : result;

const flatMap = <T, U, E extends Error>(result: Result<T, E>, fn: (value: T) => Result<U, E>): Result<U, E> => 
  result.ok ? fn(result.value) : result;

const unwrapOr = <T, E extends Error>(result: Result<T, E>, defaultValue: T): T => 
  result.ok ? result.value : defaultValue;
```

**Option Type**: Make nullability explicit

```typescript
type Option<T> = T | null;

const findUser = (id: string): Option<User> => 
  users.find(u => u.id === id) ?? null;

// Use optional chaining
const email = user?.contact?.email ?? 'no-email';
```

**try-catch Only at Boundaries**: Use only in HTTP handlers, JSON parsing, etc. Never in business logic.

## Conditional Logic Flattening

**Early Returns**: Avoid nesting, flatten with early returns

```typescript
const processUser = (user: User | null): string => {
  if (!user) return 'Failed';
  if (!user.isActive) return 'Failed';
  if (!user.hasPermission) return 'Failed';
  return 'Processed';
};
```

**Object Lookup**: Replace switch/if-else chains

```typescript
const statusMessages: Record<string, string> = {
  pending: 'Waiting',
  processing: 'In progress',
  completed: 'Done'
};

const getStatusMessage = (status: string): string =>
  statusMessages[status] ?? 'Unknown';
```

**Ternary for Simple Cases**: Use `?:` for binary choices
**Nullish Coalescing**: Use `??` for defaults, chain with `?.` for optional chaining

## Function Composition

```typescript
// Pipe (left-to-right)
const pipe = <T>(...fns: Array<(arg: T) => T>) =>
  (value: T) => fns.reduce((acc, fn) => fn(acc), value);

// Compose (right-to-left)
const compose = <T>(...fns: Array<(arg: T) => T>) =>
  (value: T) => fns.reduceRight((acc, fn) => fn(acc), value);

// Currying
const curry2 = <A, B, R>(fn: (a: A, b: B) => R) =>
  (a: A) => (b: B) => fn(a, b);
```

## Array Methods Reference

```typescript
numbers.map(n => n * 2)           // Transform
numbers.filter(n => n > 0)        // Select
numbers.reduce((a, n) => a + n)   // Aggregate
posts.flatMap(p => p.tags)        // Map + flatten
numbers.every(n => n > 0)         // All match
numbers.some(n => n > 100)        // Any match
numbers.find(n => n === target)   // First match
```

**Chain Operations**: Don't break chains into intermediate variables

```typescript
const result = users
  .filter(u => u.isActive)
  .map(u => ({ id: u.id, name: u.name }))
  .sort((a, b) => a.name.localeCompare(b.name))
  .slice(0, 10);
```

## Immutable Updates

**Objects**: Use spread operator, never mutate

```typescript
const updated = { ...user, name: 'New Name', age: 30 };

// Nested updates
const updated = {
  ...user,
  address: { ...user.address, city: 'NYC' }
};
```

**Arrays**: Use spread and array methods

```typescript
const withAdded = [...array, item];
const withUpdated = array.map((val, i) => i === idx ? newVal : val);
const withRemoved = array.filter((_, i) => i !== idx);
```

## Type Safety

**Type Guards**: Runtime validation with type narrowing

```typescript
const isUser = (value: unknown): value is User =>
  typeof value === 'object' && value !== null && 
  'id' in value && 'name' in value;
```

**Discriminated Unions**: Pattern match on discriminant field

```typescript
type ApiResponse<T> =
  | { success: true; data: T }
  | { success: false; error: string };

const handle = <T>(response: ApiResponse<T>): T | null =>
  response.success ? response.data : null;
```

## Checklist

- ✅ No loops (`for`, `while`, `for...of`)
- ✅ Array methods only (`map`, `filter`, `reduce`)
- ✅ No `try-catch` in business logic
- ✅ All errors as Result types
- ✅ No `throw` in pure functions
- ✅ Max nesting depth: 1
- ✅ No mutations (use spread)
- ✅ Use `readonly` in types
- ✅ Strict mode enabled
- ✅ All functions pure
- ✅ Pattern matching over switch
- ✅ All functions as const arrow functions
