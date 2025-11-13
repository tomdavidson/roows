# Boomerang Mode Delegation Pattern

**Date:** 2025-11-11
**Tags:** #boomerang #delegation #pattern

## Context

Complex development tasks require multiple specialized AI modes in sequence. Manual orchestration is tedious.

## Insight

Boomerang mode acts as orchestrator, breaking complex tasks into specialist subtasks, delegating to appropriate modes, and integrating results. Meta-mode for workflow automation.

## Implementation

**Boomerang Workflow:**

**1. Task Analysis**
```
Developer: "Implement JWT-based authentication system"

Boomerang: [ANALYZING TASK]
Breaking down into phases:
- Architecture design (data flow, components)
- Implementation (middleware, utilities)
- Testing (unit + integration)
- Security audit (vulnerabilities)
- Documentation (ADRs + zettels)
```

**2. Delegation Plan**
```
Boomerang: [DELEGATION PLAN]
1. Architect mode → Design token flow & API structure
2. Code mode → Implement auth middleware
3. TDD mode → Write test suite
4. Security mode → Audit for vulnerabilities
5. Docs Writer mode → Create documentation
```

**3. Execution**
```
Boomerang → Architect: "Design JWT authentication flow"
Architect: [Creates architecture diagram, API contracts]
Architect → Boomerang: ✅ Complete

Boomerang → Code: "Implement based on architecture"
Code: [Creates middleware, utilities, validation]
Code → Boomerang: ✅ Complete

[... continues through all modes ...]
```

**4. Integration**
```
Boomerang: [INTEGRATING RESULTS]
✅ Authentication system implemented
✅ Test coverage: 99% (87/88 tests passing)
✅ Security audit: 2 minor issues addressed
✅ Documentation: 3 zettels + 1 ADR created

Ready for UMB sync.
```

**Mode Capabilities:**
- **Architect**: System design, API boundaries, data flow
- **Code**: Implementation with best practices
- **TDD**: Test-first development
- **Debug**: Troubleshooting, root cause analysis
- **Security**: Vulnerability audits, threat modeling
- **DevOps**: CI/CD, infrastructure, deployment
- **Monitor**: Observability, metrics, logging
- **Optimizer**: Performance tuning, profiling
- **Docs Writer**: Technical documentation
- **Integrator**: Component integration, contracts
- **Spec Writer**: Requirements, pseudocode
- **SPARC**: Methodology-driven task breakdown
- **Ask**: Task formulation, mode selection
- **Tutorial**: SPARC learning mode

## Trade-offs

**Pros:**
- Automates complex multi-phase workflows
- Leverages specialist expertise per domain
- Integrated knowledge capture across all modes
- Reduces context switching for developer

**Cons:**
- Requires well-defined, maintained mode definitions
- Can overcomplicate simple single-phase tasks
- Learning curve to understand mode capabilities
- More complex failure scenarios (which mode failed?)

## Links

- ADR: [0006. Specialized AI Modes](../decisions/0006-specialized-ai-modes.md)
- Modes: `.roomodes/` directory
- External: [SPARC Methodology](https://github.com/ruvnet/SPARC)
