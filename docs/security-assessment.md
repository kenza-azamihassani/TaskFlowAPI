# TaskFlowAPI - Security Assessment

## OWASP API Security Top 10 (2023)

### API1 - Broken Object Level Authorization
- Control: Task ownership verification.
- Implementation: Filtering by task ID and authenticated owner ID.
- Evidence: Unit test using a mocked database.
- Limitation: Full multi-user integration testing remains necessary.

### API2 - Broken Authentication
- Control: JWT authentication and password hashing.
- JWT algorithm: HS256.
- Token lifetime: 30 minutes.
- Evidence: JWT signature and expiration claim verification.

### API3 - Broken Object Property Level Authorization
- Control: Explicit Pydantic request and response schemas.
- User roles and task ownership are assigned server-side.

### API4 - Unrestricted Resource Consumption
- Control: Login rate limiting.
- Configuration: 5 requests per minute.
- Additional control: Input length validation.
- Limitation: Rate limiting does not cover every endpoint.

### API8 - Security Misconfiguration
- Swagger, ReDoc and OpenAPI disabled in production.
- Debug mode disabled.
- Sensitive configuration stored in environment variables.
- Local-only Docker port exposure.

## Automated Testing
- 5 tests passed.
- 0 failures.
- 1 dependency deprecation warning.

## Limitations
- No comprehensive penetration test.
- No independent production security audit.
- Additional integration and security testing recommended.

## Conclusion
TaskFlowAPI implements selected OWASP API security controls
within an academic development environment.

Author: Kenza Azami Hassani
Academic year: 2026/2027
