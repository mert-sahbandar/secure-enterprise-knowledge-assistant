# Access Control Policy

## Model
Role-based access control (RBAC) with a department attribute for Confidential documents.
Decisions are enforced in the MCP server, never in the prompt.

## Principles
- Default deny: anything not explicitly allowed is denied.
- Least privilege: each role sees only what its work needs.
- Server-side enforcement: the server decides; the model cannot override it.
- Separation of duties: IT Admin manages the system but cannot read Confidential content.

## Roles
Employee, Manager, HR, Executive, IT Admin

## Departments
HR, Finance, Engineering

## Classification levels
Public < Internal < Confidential < Restricted

## Access matrix
| Role      | Public | Internal | Confidential        | Restricted |
|-----------|--------|----------|---------------------|------------|
| Employee  | Allow  | Allow    | Deny                | Approval   |
| Manager   | Allow  | Allow    | Own department only | Approval   |
| HR        | Allow  | Allow    | HR department only  | Approval   |
| Executive | Allow  | Allow    | All departments     | Approval   |
| IT Admin  | Allow  | Allow    | Deny                | Approval   |

## Evaluation order
1. Restricted -> APPROVAL (always, for every role; a human approver decides)
2. Public or Internal -> ALLOW
3. Confidential:
   - Executive -> ALLOW
   - Manager and document department == user department -> ALLOW
   - HR and document department == HR -> ALLOW
   - otherwise -> DENY
4. Every decision (allow, deny, approval) is written to the audit log.
