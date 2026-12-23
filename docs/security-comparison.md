# Security Controls - Before and After

| Security risk | Without protection (conceptual) | Implemented protection |
|---|---|---|
| Unauthorized access | Protected resources accessible without authentication | JWT authentication |
| BOLA | Missing ownership verification | Owner-based authorization |
| Password exposure | Plaintext password storage | Password hashing |
| Excessive login requests | Unlimited login attempts | Rate limiting |
| Invalid input | Unrestricted input fields | Pydantic validation |
| Documentation exposure | Public API documentation | Documentation disabled in production |
| Secret exposure | Secrets stored in source code | Environment variables |

The unprotected scenarios describe conceptual risks.
They are not claimed as experimentally reproduced vulnerabilities.

The implemented controls are documented in the source code
and supported by available validation results.
