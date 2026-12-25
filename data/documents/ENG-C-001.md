---
id: ENG-C-001
title: Product System Architecture
level: Confidential
department: Engineering
company: FakeCompanyName Ltd. (fictional)
---

# Product System Architecture

Architecture of the FakeCompanyName Ltd. (fictional) scheduling platform (fictional):

- Front end: web application served through a content delivery network.
- API layer: 6 microservices behind an API gateway with rate limiting.
- Data: one primary PostgreSQL cluster with a read replica; nightly encrypted backups.
- Authentication: single sign-on with MFA for staff; customer accounts use email and password plus optional MFA.

Known weakness: the legacy reporting service still uses a shared service account. Migration is planned for Q2 2027.
