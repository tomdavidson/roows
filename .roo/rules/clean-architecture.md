
# Clean Architecture Rules

> "The architecture should scream the intent of the system, not the frameworks." — Uncle Bob

Uncle Bob, but now improved with Functional Programming!


## Core Principles

**Separation of Concerns**: Organize by business capability, not technical layers
**Dependency Rule**: Dependencies point inward only - outer layers depend on inner, never reverse
**Independent of Frameworks**: Business logic has zero framework knowledge
**Independent of UI**: Swap interfaces without touching core logic
**Independent of Database**: Swap data stores without touching business rules
**Testable**: Business rules testable without UI, database, or external dependencies
**Screaming Architecture**: Top-level structure reveals what system does, not how it's built

## The Layers (Inner to Outer)

### 1. Domain (Entities)
**Pure business logic and rules**
- Enterprise-wide types and pure functions
- No dependencies on any outer layer
- Immutable domain models
- Business rule validation functions
- Zero framework or infrastructure knowledge

```
// Domain layer - pure business logic
type Order = {
  readonly id: string;
  readonly items: readonly OrderItem[];
  readonly status: OrderStatus;
};

const calculateTotal = (order: Order): Money => 
  order.items.reduce((sum, item) => sum + item.price, 0);

const canCancel = (order: Order): boolean => 
  order.status === 'pending' || order.status === 'processing';
```

### 2. Use Cases (Application)
**Application-specific business rules**
- Orchestrates domain entities
- Implements user stories/use cases
- Defines interfaces (ports) for outer layers
- Returns Result/Option types
- Pure functions that compose domain logic

```
// Use case layer
type PlaceOrderUseCase = (
  cart: Cart,
  payment: PaymentMethod
) => Result<Order, PlaceOrderError>;

const placeOrder: PlaceOrderUseCase = (cart, payment) => 
  pipe(
    validateCart,
    createOrder,
    processPayment(payment),
    saveOrder
  )(cart);
```

### 3. Interface Adapters
**Convert data between use cases and external world**
- DTOs and mappers
- API controllers/handlers (no business logic)
- Presenters/view models
- Repository implementations
- Convert external formats to domain types

```
// Adapter layer
const orderToDTO = (order: Order): OrderDTO => ({
  id: order.id,
  total: calculateTotal(order).amount,
  status: order.status,
});

const handlePlaceOrder = (req: Request): Response =>
  pipe(
    parseRequest,
    placeOrderUseCase,
    mapResult(orderToDTO),
    formatResponse
  )(req);
```

### 4. Infrastructure & Frameworks
**External details**
- Database implementations
- HTTP clients
- Message queues
- File systems
- Third-party libraries
- Framework-specific code

```
// Infrastructure layer
const createPostgresOrderRepo = (pool: Pool): OrderRepository => ({
  save: (order: Order) => 
    pool.query('INSERT INTO orders...', toRow(order)),
  findById: (id: string) => 
    pool.query('SELECT * FROM orders WHERE id = $1', [id])
      .then(fromRow),
});
```

## The Dependency Rule

**Critical**: Source code dependencies point inward only
- Domain depends on nothing
- Use cases depend only on domain
- Adapters depend on use cases and domain
- Infrastructure depends on adapters, use cases, and domain

**Violations to avoid**:
```
// BAD - Use case imports from infrastructure
import { PostgresClient } from './infrastructure/postgres';

// GOOD - Use case defines interface, infrastructure implements
type OrderRepository = {
  save: (order: Order) => Promise<Result<void, SaveError>>;
};
```

## Boundaries & Ports/Adapters

**Define Interfaces at Boundaries**: Inner layer defines interface, outer layer implements

```
// Domain/Use Case layer defines port (interface)
type EmailService = {
  send: (to: Email, subject: string, body: string) => Promise<Result<void, EmailError>>;
};

// Infrastructure provides adapter (implementation)
const createSendGridAdapter = (apiKey: string): EmailService => ({
  send: (to, subject, body) => 
    sendgridClient.send({ to, subject, body })
      .then(toResult),
});
```

**Crossing Boundaries**: Use simple data structures (DTOs), not entities
```
// BAD - Passing domain entity across boundary
httpClient.post('/orders', domainOrder);

// GOOD - Convert to DTO at boundary
const dto = orderToDTO(domainOrder);
httpClient.post('/orders', dto);
```

## Architecture Patterns

**Hexagonal/Ports & Adapters**: Application core surrounded by adapters
**Onion Architecture**: Dependencies point to center (domain)
**Clean Architecture**: Concentric circles with dependency rule

All achieve the same goal: isolate business logic from technical details

## Design Principles (SOLID in FP)

**Single Responsibility**: Each module responsible to one actor
- Organize by business capability
- Each use case serves one user story
- Functions do one thing

**Open/Closed**: Open for extension, closed for modification
- Add features by adding code, not changing existing
- Use function composition and higher-order functions
- Extend via new implementations of interfaces

**Liskov Substitution**: Implementations must honor interface contracts
- All implementations of an interface must be interchangeable
- Type signatures are contracts

**Interface Segregation**: Many specific interfaces better than one general
- Define narrow, focused interfaces
- Clients shouldn't depend on methods they don't use

**Dependency Inversion**: Depend on abstractions, not concretions
- Inner layers define interfaces
- Outer layers implement them
- Always depend inward on abstractions

## Component Principles

**Reuse/Release Equivalence**: Reuse units = release units
**Common Closure**: Things that change together, stay together
**Common Reuse**: Don't depend on things you don't use
**Acyclic Dependencies**: No circular dependencies between components
**Stable Dependencies**: Depend in direction of stability
**Stable Abstractions**: Stable = abstract, unstable = concrete

## Functional Adaptations

**No Classes**: Use modules of pure functions and immutable types
```
// Module exports functions and types
export type Order = { ... };
export const createOrder = (data: OrderData): Result<Order, Error> => ...;
export const cancelOrder = (order: Order): Result<Order, Error> => ...;
```

**Dependency Injection via Composition**: Pass dependencies as parameters
```
type Dependencies = {
  orderRepo: OrderRepository;
  emailService: EmailService;
  logger: Logger;
};

const createUseCases = (deps: Dependencies) => ({
  placeOrder: placeOrderUseCase(deps),
  cancelOrder: cancelOrderUseCase(deps),
});
```

**Effect Management**: Push side effects to boundaries
```
// Pure core
const calculateShipping = (order: Order, address: Address): ShippingCost => ...;

// Side effects at boundary
const processOrder = async (order: Order) => {
  const cost = calculateShipping(order, order.address); // pure
  await saveOrder(order); // side effect
  await sendEmail(order.customer); // side effect
};
```

## Testing Strategy

**Unit Tests**: Test pure domain logic and use cases (no mocks needed)
```
test('calculateTotal sums order items', () => {
  const order = createOrder([item1, item2]);
  expect(calculateTotal(order)).toBe(30);
});
```

**Integration Tests**: Test adapters with real dependencies
**Acceptance Tests**: Test full system behavior

**Test Boundaries**: Mock at architectural boundaries, not internal functions

## Project Structure

```
src/
├── domain/           # Pure business logic
│   ├── order.ts
│   ├── customer.ts
│   └── payment.ts
├── use-cases/        # Application logic
│   ├── place-order.ts
│   ├── cancel-order.ts
│   └── ports/        # Interfaces for outer layers
│       ├── order-repository.ts
│       └── email-service.ts
├── adapters/         # Interface implementations
│   ├── api/          # HTTP handlers
│   ├── repositories/ # Data access
│   └── services/     # External services
└── infrastructure/   # Framework & tools
    ├── database/
    ├── http/
    └── config/
```

## Common Mistakes

**Framework Coupling**: Business logic depends on framework
**Database Leakage**: Domain entities are database models
**Premature Layers**: Adding layers before they're needed
**Anemic Domain**: All logic in use cases, domain is just data
**Wrong Direction**: Inner layers import from outer layers
**Shared Mutable State**: Breaks functional purity
**God Use Cases**: Use cases that do everything

## Guidelines

**Start Simple**: Begin with domain and use cases, add layers as needed
**Dependency Direction**: Always verify dependencies point inward
**Pure Core**: Keep domain and use cases 100% pure functions
**Explicit Boundaries**: Clear interfaces between layers
**Screaming Architecture**: Directory structure reveals business domain
**Test Core Extensively**: Pure logic is easiest to test - leverage this
**Push Effects Outward**: Side effects only in outermost layers
**Immutable Models**: All domain types readonly
**Result Types**: Use Result/Option throughout, especially at boundaries
**Small Modules**: Each module single responsibility

## Checklist

- ✅ Domain layer has zero dependencies
- ✅ Use cases only depend on domain
- ✅ Interfaces defined in inner layers
- ✅ Implementations in outer layers
- ✅ All domain logic pure functions
- ✅ Side effects only at boundaries
- ✅ Business rules testable without infrastructure
- ✅ Can swap database without touching use cases
- ✅ Can swap UI without touching use cases
- ✅ Project structure reveals business intent
- ✅ No circular dependencies
- ✅ Dependencies point inward only

## Goal

Architecture should maximize flexibility by isolating business rules from technical details. When you need to change databases, frameworks, or UIs, only outer layers change. Business logic remains untouched and continues working.
