# Testing

Run: `python -m pytest tests -q` (16 automated tests, all passing at submission time).

| Report ID | Scenario | Automated test |
|---|---|---|
| TC01 | Valid registration creates one account | `test_tc01_valid_registration` |
| TC02 | Empty name rejected | `test_tc02_missing_name` |
| TC03 | Invalid email rejected | `test_tc03_invalid_email` |
| TC04 | Duplicate email (case-insensitive) blocked | `test_tc04_duplicate_email` |
| TC05 | Weak password rejected | `test_tc05_weak_password` |
| TC06 | Password/confirmation mismatch | `test_tc06_password_mismatch` |
| TC07 | Corrected resubmission accepted | `test_tc07_corrected_after_error` |
| TC08 | Valid login opens profile | `test_tc08_login_ok_and_tc10_tc11` |
| TC09 | Wrong password denied | `test_tc09_wrong_password` |
| TC10 | Profile without login redirected | `test_tc08_login_ok_and_tc10_tc11` |
| TC11 | Profile unavailable after logout | `test_tc08_login_ok_and_tc10_tc11` |
| TC12 | Ordinary user blocked from admin page | `test_tc12_user_cannot_open_admin` |

Security checks: password stored only as a hash (`test_password_is_hashed`), SQL injection treated as data
(`test_sql_injection_treated_as_data`), production refuses to start without a secret key, admin API requires the admin role.

Not yet covered (listed as future work in the report): rate limiting, CSRF tokens, email verification.
