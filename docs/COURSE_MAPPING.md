# Course-to-Project Mapping

| # | Course | Concept used | Where in the project |
|---|---|---|---|
| 1 | Claude 101 | Connectors (linking Claude to external tools and company knowledge) and Skills (reusable instructions) | `mcp_server/` acts as the connector to the company documents; answer-format skill in `skills/` (planned) |
| 2 | AI Fluency: Framework & Foundations | Diligence (transparent, accountable AI use) and Discernment (critically evaluating AI output) | Diligence: `AI_USE_LOG.md` and the report section "AI Tools Used". Discernment: security-checker agent that reviews every answer for leaks before it is shown (planned) |
