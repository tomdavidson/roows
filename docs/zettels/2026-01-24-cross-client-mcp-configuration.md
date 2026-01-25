# Cross-Client MCP Configuration

ZFlow can run identically across multiple MCP clients (Roo, LibreChat, Perplexity via mcp-superassistant) without client-specific code changes. The "special construction" is entirely in prompts and MCP server config.

## Context

When expanding zflow beyond Roo/VSCode to chat interfaces, the question arises: do we need custom plugins or client modifications? No—MCP standardizes the interface.

## Pattern

### 1. Shared MCP Server Config

All clients point at the same servers:
```json
{
  "shodh-memory": {
    "command": "npx",
    "args": ["-y", "@shodh/memory-mcp"],
    "env": {
      "SHODH_DATA_DIR": "~/.shodh",
      "SHODH_DEFAULT_USER": "tom"
    }
  },
  "filesystem": {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-filesystem", "/home/tom/Projects"]
  }
}
```

### 2. Project ID Passed Per-Call, Not Hardcoded

The project context comes from the conversation, not the config:
- System prompt sets current project
- Tool calls include `project:{name}` in metadata
- Same Shodh instance serves all projects

### 3. Prompt-Level "Construction"

The zflow workflow (when to create zettels, UMB sync, etc.) is encoded in system prompts, not client code:
- `.roomodes` for Roo
- System prompt preset for LibreChat
- Custom instructions for Perplexity

### 4. Capability Differences

| Client | Memory | Todos | Read Files | Write Files |
|--------|--------|-------|------------|-------------|
| Roo + VSCode | ✅ | ✅ | ✅ | ✅ |
| LibreChat | ✅ | ✅ | ✅ | ✅ (via filesystem MCP) |
| Perplexity + mcp-superassistant | ✅ | ✅ | ✅ | ✅ (via filesystem MCP) |

All have full capability if filesystem MCP is configured with write access.

## Key Insight

> MCP is the abstraction layer. Prompts are the workflow layer. Clients are just UI.

No client-specific plugins needed—just:
1. MCP config pointing at shared servers
2. System prompts teaching the AI the workflow
3. Consistent ID conventions

## Related
- [ADR-0008](../adrs/0008-single-shodh-instance-tenant-isolation.md)
- [[UMB Sync Pattern]](20251111-umb-sync-pattern.md)
- [[Knowledge Promotion Workflow]](20251111-knowledge-promotion-workflow.md)

---
Created: 2026-01-24
Tags: #mcp #configuration #multi-client #zflow
Source: mcp-superassistant
