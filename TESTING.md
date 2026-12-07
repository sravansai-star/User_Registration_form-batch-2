# Testing

Run the automated test suite:
```bash
python -m pytest tests -v
```
Current suite: **25 automated tests** covering all report test cases (`TC01`–`TC12`) plus security, persistence, profile editing, Vercel serverless compatibility, and API contracts.

| Report ID | Scenario | Automated Test |
|---|---|---|
| TC01 | Valid registration creates user, profile, and audit record | `test_tc01_valid_registration` |
| TC02 | Empty full name rejected | `test_tc02_missing_name` |
| TC03 | Invalid email syntax rejected | `test_tc03_invalid_email` |
| TC04 | Duplicate email (case-insensitive) blocked | `test_tc04_duplicate_email` |
| TC05 | Weak password rejected | `test_tc05_weak_password` |
| TC06 | Password and confirmation mismatch rejected | `test_tc06_password_mismatch` |
| TC07 | Corrected resubmission accepted | `test_tc07_corrected_after_error` |
| TC08 | Valid login creates session and opens profile | `test_tc08_login_ok_and_tc10_tc11` |
| TC09 | Wrong password denied (`401`) | `test_tc09_wrong_password` |
| TC10 | Unauthenticated profile access redirected | `test_tc08_login_ok_and_tc10_tc11` |
| TC11 | Profile unavailable after logout | `test_tc08_login_ok_and_tc10_tc11` |
| TC12 | Ordinary user blocked from admin panel (`403`) | `test_tc12_user_cannot_open_admin` |

## Additional Functional, Persistence & Security Tests
- **Password Hashing**: `test_password_is_hashed` verifies plaintext passwords are never stored.
- **SQL Injection Resistance**: `test_sql_injection_treated_as_data` verifies parameterized queries neutralize SQL payloads.
- **Phone Normalization & Validation**: `test_phone_validation_and_normalization` checks digit rules and formatting cleanup.
- **Profile Viewing & Editing**: `test_profile_edit_html_and_api` verifies atomic updates across `users` and `profiles`.
- **Session Invalidation on Deactivation**: `test_admin_bootstrap_deactivation_invalidates_active_session` confirms deactivated users lose active session access immediately.
- **CSRF Protection**: `test_csrf_protection_on_authenticated_forms` verifies forged authenticated form POSTs are rejected (`403`).
- **Rate Limiting**: `test_rate_limiting` verifies repeated auth requests trigger `429 Too Many Requests`.
- **Database Persistence**: `test_database_persistence_across_app_restart` verifies accounts persist across application restarts.
- **API & Error Contracts**: `test_api_flow_logout_and_no_password_hash_leak`, `test_malformed_json_body_handled_safely`, `test_health_endpoint`, `test_error_handlers_json_and_html`, `test_production_requires_secret_key`, and `test_postgres_url_helpers`.
