# Sign-in security test pack (EPIC-LGN-01, security cases)

Cases of `TC-LGN01-*`, kinds S. Result: R75 release run 2026-12-09, every test passed (see the release test-results).

52 cases in 86 files.

| Case | Kind | Files |
|---|---|---|
| TC-LGN01-001-S01 | security | `backend/apps/admin_api/presenters/auth/test_auth_presenter.py`<br>`backend/libs/accounts/errors/test_account_locked_exception.py`<br>`backend/libs/accounts/errors/test_invalid_credentials_exception.py`<br>`backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/libs/accounts/services/test_step_one_token_service.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-S02 | security | `backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-S03 | security | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/schemas/auth/test_login_request_schema.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-002-S01 | security | `backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S02 | security | `backend/libs/accounts/services/test_accepted_code_service.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S03 | security | `backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/libs/accounts/services/test_session_issue_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S04 | security | `backend/libs/accounts/policies/test_return_path_policy.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S05 | security | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/schemas/auth/test_code_request_schema.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-003-S01 | security | `backend/libs/accounts/services/test_failed_attempt_service.py`<br>`backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-003-S02 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-003-S10 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-S11 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-S20 | security | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-S21 | security | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-004-S01 | security | `backend/libs/access/services/test_session_authentication_service.py`<br>`backend/libs/accounts/services/test_session_lifecycle_service.py`<br>`backend/tests/api/test_refresh_logout_api.py` |
| TC-LGN01-004-S02 | security | `backend/libs/accounts/services/test_code_step_service.py` |
| TC-LGN01-004-S03 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S04 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S05 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S06 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S07 | security | `backend/libs/accounts/services/test_code_step_service.py` |
| TC-LGN01-004-S10 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-S20 | security | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-005-S01 | security | `backend/apps/admin_api/routers/auth_settings/test_auth_settings_router.py` |
| TC-LGN01-005-S10 | security | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-006-S01 | security | `backend/apps/admin_api/composition/test_tenant_composition.py`<br>`backend/libs/accounts/enums/test_auth_event_enum.py`<br>`backend/libs/accounts/services/test_auth_audit_service.py`<br>`backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/libs/accounts/utils/test_audit_field_filter_util.py`<br>`backend/tests/security/test_auth_audit.py` |
| TC-LGN01-006-S02 | security | `backend/libs/accounts/enums/test_auth_event_enum.py`<br>`backend/tests/security/test_auth_audit.py` |
| TC-LGN01-007-S01 | security | `backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_link_check_service.py`<br>`backend/tests/postgres/test_tenant_onboarding_on_postgres.py`<br>`backend/tests/security/test_link_check_controls.py` |
| TC-LGN01-008-S01 | security | `backend/libs/accounts/errors/test_password_rejected_exception.py`<br>`backend/libs/accounts/policies/test_password_policy.py`<br>`backend/libs/accounts/services/test_set_password_service.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/postgres/test_set_password_on_postgres.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-008-S02 | security | `backend/apps/admin_api/presenters/test_error_presenter.py`<br>`backend/apps/admin_api/utils/test_no_store_response_util.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-008-S03 | security | `backend/apps/admin_api/schemas/auth/test_set_password_request_schema.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-009-S01 | security | `backend/libs/accounts/services/test_mfa_enrolment_service.py`<br>`backend/libs/accounts/services/test_mfa_secret_cipher_service.py`<br>`backend/tests/api/test_mfa_enrolment_api.py` |
| TC-LGN01-009-S02 | security | `backend/libs/accounts/services/test_mfa_enrolment_service.py` |
| TC-LGN01-010-S02 | security | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py` |
| TC-LGN01-010-S03 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-S04 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-011-S01 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/policies/test_approver_rule_policy.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-011-S02 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/policies/test_approver_rule_policy.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`backend/libs/accounts/services/test_reset_list_service.py` |
| TC-LGN01-011-S03 | security | `backend/libs/accounts/services/test_auth_audit_service.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx` |
| TC-LGN01-011-S04 | security | `backend/libs/accounts/services/test_reset_list_service.py` |
| TC-LGN01-013-S01 | security | `backend/apps/admin_api/dependencies/test_public_routes_dependency.py`<br>`backend/tests/security/test_route_inventory_admin_api.py` |
| TC-LGN01-013-S02 | security | `backend/apps/admin_api/dependencies/test_public_routes_dependency.py`<br>`backend/tests/security/test_route_inventory_admin_api.py` |
| TC-LGN01-014-S01 | security | `backend/apps/control_panel/test_main.py`<br>`backend/tests/security/test_create_super_admin_command.py` |
| TC-LGN01-015-S01 | security | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/constants/auth.constants.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-S02 | security | `frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-016-S01 | security | `frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/src/features/auth/types/auth.types.test.ts`<br>`frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-017-S01 | security | `backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-017-S02 | security | `backend/apps/admin_api/composition/test_tenant_composition.py` |
| TC-LGN01-018-S01 | security | `backend/tests/postgres/test_credential_journey_on_postgres.py`<br>`frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/src/features/auth/schemas/setPasswordSchema.test.ts`<br>`frontend/src/features/auth/utils/linkTokenUtil.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-019-S01 | security | `backend/apps/admin_api/utils/test_platform_admin_seed_util.py`<br>`frontend/src/features/auth/components/QrCodeImage/QrCodeImage.test.tsx`<br>`frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.test.tsx`<br>`frontend/src/features/auth/hooks/useMfaSetup.test.ts`<br>`frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-020-S01 | security | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/src/features/auth/hooks/useResetRequest.test.ts`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-021-S01 | security | `frontend/src/app/(public)/login/page.test.tsx`<br>`frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx`<br>`frontend/src/features/console/constants/consoleNav.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
