# Whole-console test pack (EPIC-LGN-01, all cases)

Cases of `TC-LGN01-*`. Result: R75 release run 2026-12-09, every test passed (see the release test-results).

238 cases in 157 files.

| Case | Kind | Files |
|---|---|---|
| TC-LGN01-001-J01 | unit | `backend/apps/admin_api/presenters/auth/test_auth_presenter.py`<br>`backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/libs/accounts/enums/test_admin_role_enum.py`<br>`backend/libs/accounts/repositories/admin_user/test_admin_user.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-P01 | API | `backend/apps/admin_api/presenters/auth/test_auth_presenter.py`<br>`backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/libs/accounts/enums/test_admin_role_enum.py`<br>`backend/libs/accounts/repositories/admin_user/test_admin_user.py`<br>`backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-S01 | security | `backend/apps/admin_api/presenters/auth/test_auth_presenter.py`<br>`backend/libs/accounts/errors/test_account_locked_exception.py`<br>`backend/libs/accounts/errors/test_invalid_credentials_exception.py`<br>`backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/libs/accounts/services/test_step_one_token_service.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-S02 | security | `backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-001-S03 | security | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/schemas/auth/test_login_request_schema.py`<br>`backend/tests/api/test_login_api.py` |
| TC-LGN01-002-J01 | unit | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/config/test_console_routes.py`<br>`backend/libs/accounts/policies/test_return_path_policy.py`<br>`backend/libs/accounts/repositories/admin_session/test_admin_session.py`<br>`backend/libs/accounts/repositories/mfa_factor/test_mfa_factor.py`<br>`backend/libs/accounts/services/test_session_issue_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-J02 | unit | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/libs/accounts/errors/test_invalid_code_exception.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-P01 | API | `backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/libs/accounts/policies/test_return_path_policy.py`<br>`backend/libs/accounts/repositories/admin_session/test_admin_session.py`<br>`backend/libs/accounts/repositories/mfa_factor/test_mfa_factor.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/libs/accounts/services/test_session_issue_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-P02 | API | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S01 | security | `backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S02 | security | `backend/libs/accounts/services/test_accepted_code_service.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S03 | security | `backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/libs/accounts/services/test_session_issue_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S04 | security | `backend/libs/accounts/policies/test_return_path_policy.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-002-S05 | security | `backend/apps/admin_api/routers/auth/test_auth_router.py`<br>`backend/apps/admin_api/schemas/auth/test_code_request_schema.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/tests/api/test_code_step_api.py` |
| TC-LGN01-003-E04 | end to end | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-003-E05 | end to end | `backend/libs/accounts/services/test_host_unlock_service.py` |
| TC-LGN01-003-E10 | end to end | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-E20 | end to end | `frontend/src/features/users/types/users.types.test.ts` |
| TC-LGN01-003-E21 | end to end | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-E22 | end to end | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-E23 | end to end | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-003-E24 | end to end | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-003-E25 | end to end | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-003-E26 | end to end | `frontend/src/app/(console)/platform/administrators/page.test.tsx`<br>`frontend/src/app/(console)/users/page.test.tsx` |
| TC-LGN01-003-E27 | end to end | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-E28 | end to end | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-E29 | end to end | `frontend/src/features/users/components/UsersRoute/UsersRoute.test.tsx` |
| TC-LGN01-003-E30 | end to end | `frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-003-E40 | end to end | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-003-E41 | end to end | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-003-J01 | unit | `backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-003-J02 | unit | `backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-003-J03 | unit | `backend/libs/accounts/errors/test_forbidden_unlock_exception.py` |
| TC-LGN01-003-J05 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-003-J06 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx` |
| TC-LGN01-003-J07 | unit | `backend/libs/accounts/services/test_host_unlock_service.py` |
| TC-LGN01-003-J10 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-J11 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-J12 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-J13 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-J20 | unit | `frontend/src/features/users/types/users.types.test.ts` |
| TC-LGN01-003-J21 | unit | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-J22 | unit | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-J23 | unit | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-003-J24 | unit | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-003-J25 | unit | `frontend/src/app/(console)/platform/administrators/page.test.tsx`<br>`frontend/src/app/(console)/users/page.test.tsx` |
| TC-LGN01-003-J26 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-J27 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-J28 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-J29 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-003-J30 | unit | `frontend/src/features/users/components/UsersRoute/UsersRoute.test.tsx`<br>`frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-003-J40 | unit | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-003-J41 | unit | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-003-P01 | API | `backend/libs/accounts/services/test_failed_attempt_service.py`<br>`backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-003-P02 | API | `backend/libs/accounts/services/test_code_step_service.py`<br>`backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-003-P03 | API | `backend/libs/accounts/errors/test_forbidden_unlock_exception.py` |
| TC-LGN01-003-S01 | security | `backend/libs/accounts/services/test_failed_attempt_service.py`<br>`backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-003-S02 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-003-S10 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-S11 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-003-S20 | security | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-003-S21 | security | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-004-E01 | end to end | `backend/apps/admin_api/routers/auth/test_session_router.py` |
| TC-LGN01-004-E10 | end to end | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-E20 | end to end | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-004-E21 | end to end | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-004-E22 | end to end | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-004-E23 | end to end | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-004-E42 | end to end | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-004-J01 | unit | `backend/apps/admin_api/routers/auth/test_session_router.py` |
| TC-LGN01-004-J10 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J11 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J12 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J13 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J14 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J15 | unit | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-J20 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-004-J21 | unit | `frontend/src/features/users/components/UsersPage/UsersPage.test.tsx` |
| TC-LGN01-004-J22 | unit | `frontend/src/features/users/components/UsersRoute/UsersRoute.test.tsx` |
| TC-LGN01-004-J23 | unit | `frontend/src/features/users/hooks/useUsers.test.tsx` |
| TC-LGN01-004-J24 | unit | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-004-J42 | unit | `frontend/tests/e2e/users.spec.ts` |
| TC-LGN01-004-P01 | API | `backend/apps/admin_api/routers/auth/test_session_router.py`<br>`backend/apps/admin_api/utils/test_auth_cookie_util.py`<br>`backend/libs/accounts/services/test_code_step_service.py`<br>`backend/libs/accounts/services/test_session_lifecycle_service.py`<br>`backend/tests/api/test_refresh_logout_api.py` |
| TC-LGN01-004-P02 | API | `backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/libs/accounts/services/test_session_lifecycle_service.py` |
| TC-LGN01-004-S01 | security | `backend/libs/access/services/test_session_authentication_service.py`<br>`backend/libs/accounts/services/test_session_lifecycle_service.py`<br>`backend/tests/api/test_refresh_logout_api.py` |
| TC-LGN01-004-S02 | security | `backend/libs/accounts/services/test_code_step_service.py` |
| TC-LGN01-004-S03 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S04 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S05 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S06 | security | `backend/libs/accounts/services/test_login_flow_service.py` |
| TC-LGN01-004-S07 | security | `backend/libs/accounts/services/test_code_step_service.py` |
| TC-LGN01-004-S10 | security | `backend/apps/admin_api/routers/users/test_users_router.py` |
| TC-LGN01-004-S20 | security | `frontend/src/features/users/services/users.service.test.ts` |
| TC-LGN01-005-F01 | front-end unit | `backend/apps/admin_api/routers/auth_settings/test_auth_settings_router.py` |
| TC-LGN01-005-F10 | front-end unit | `frontend/src/features/authsettings/services/authsettings.service.test.ts` |
| TC-LGN01-005-J01 | unit | `backend/apps/admin_api/routers/auth_settings/test_auth_settings_router.py` |
| TC-LGN01-005-J10 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J11 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J12 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J13 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J14 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J15 | unit | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-005-J30 | unit | `frontend/tests/e2e/auth-settings.spec.ts` |
| TC-LGN01-005-J31 | unit | `frontend/tests/e2e/auth-settings.spec.ts` |
| TC-LGN01-005-J32 | unit | `frontend/tests/e2e/auth-settings.spec.ts` |
| TC-LGN01-005-P01 | API | `backend/libs/accounts/services/test_auth_settings_service.py`<br>`backend/tests/postgres/test_auth_settings_on_postgres.py` |
| TC-LGN01-005-P02 | API | `backend/libs/accounts/services/test_auth_settings_service.py`<br>`backend/tests/postgres/test_auth_settings_on_postgres.py` |
| TC-LGN01-005-S01 | security | `backend/apps/admin_api/routers/auth_settings/test_auth_settings_router.py` |
| TC-LGN01-005-S10 | security | `frontend/src/features/authsettings/components/AuthSettingsRoute/AuthSettingsRoute.test.tsx` |
| TC-LGN01-006-E01 | end to end | `backend/apps/admin_api/composition/test_tenant_composition.py` |
| TC-LGN01-006-J01 | unit | `backend/apps/admin_api/composition/test_tenant_composition.py` |
| TC-LGN01-006-P01 | API | `backend/libs/accounts/services/test_auth_audit_service.py` |
| TC-LGN01-006-P02 | API | `backend/libs/accounts/services/test_auth_audit_service.py` |
| TC-LGN01-006-S01 | security | `backend/apps/admin_api/composition/test_tenant_composition.py`<br>`backend/libs/accounts/enums/test_auth_event_enum.py`<br>`backend/libs/accounts/services/test_auth_audit_service.py`<br>`backend/libs/accounts/services/test_login_flow_service.py`<br>`backend/libs/accounts/utils/test_audit_field_filter_util.py`<br>`backend/tests/security/test_auth_audit.py` |
| TC-LGN01-006-S02 | security | `backend/libs/accounts/enums/test_auth_event_enum.py`<br>`backend/tests/security/test_auth_audit.py` |
| TC-LGN01-007-J01 | unit | `backend/apps/admin_api/routers/auth/test_credential_links_router.py`<br>`backend/apps/admin_api/schemas/auth/test_link_check_request_schema.py`<br>`backend/libs/accounts/enums/test_auth_link_enum.py`<br>`backend/libs/accounts/errors/test_link_invalid_exception.py`<br>`backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_invitation_link_service.py` |
| TC-LGN01-007-J02 | unit | `backend/libs/accounts/enums/test_auth_link_enum.py`<br>`backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_link_check_service.py` |
| TC-LGN01-007-P01 | API | `backend/apps/admin_api/routers/auth/test_credential_links_router.py`<br>`backend/apps/admin_api/schemas/auth/test_link_check_request_schema.py`<br>`backend/libs/accounts/enums/test_auth_link_enum.py`<br>`backend/libs/accounts/errors/test_link_invalid_exception.py`<br>`backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_invitation_link_service.py`<br>`backend/libs/accounts/services/test_link_check_service.py`<br>`backend/tests/api/test_link_check_api.py`<br>`backend/tests/postgres/test_tenant_onboarding_on_postgres.py` |
| TC-LGN01-007-P02 | API | `backend/libs/accounts/enums/test_auth_link_enum.py`<br>`backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_link_check_service.py`<br>`backend/tests/api/test_link_check_api.py` |
| TC-LGN01-007-S01 | security | `backend/libs/accounts/services/test_flow_value_service.py`<br>`backend/libs/accounts/services/test_link_check_service.py`<br>`backend/tests/postgres/test_tenant_onboarding_on_postgres.py`<br>`backend/tests/security/test_link_check_controls.py` |
| TC-LGN01-008-J01 | unit | `backend/libs/accounts/errors/test_password_rejected_exception.py`<br>`backend/libs/accounts/services/test_set_password_service.py`<br>`backend/tests/api/test_set_password_api.py` |
| TC-LGN01-008-J02 | unit | `backend/libs/accounts/services/test_set_password_service.py`<br>`backend/tests/api/test_set_password_api.py` |
| TC-LGN01-008-P01 | API | `backend/libs/accounts/errors/test_password_rejected_exception.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/postgres/test_set_password_on_postgres.py` |
| TC-LGN01-008-S01 | security | `backend/libs/accounts/errors/test_password_rejected_exception.py`<br>`backend/libs/accounts/policies/test_password_policy.py`<br>`backend/libs/accounts/services/test_set_password_service.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/postgres/test_set_password_on_postgres.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-008-S02 | security | `backend/apps/admin_api/presenters/test_error_presenter.py`<br>`backend/apps/admin_api/utils/test_no_store_response_util.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-008-S03 | security | `backend/apps/admin_api/schemas/auth/test_set_password_request_schema.py`<br>`backend/tests/api/test_set_password_api.py`<br>`backend/tests/security/test_set_password_controls.py` |
| TC-LGN01-009-J01 | unit | `backend/apps/admin_api/schemas/auth/test_mfa_register_request_schema.py`<br>`backend/libs/accounts/services/test_mfa_enrolment_service.py`<br>`backend/libs/accounts/services/test_mfa_secret_cipher_service.py`<br>`backend/tests/api/test_mfa_enrolment_api.py` |
| TC-LGN01-009-P01 | API | `backend/apps/admin_api/schemas/auth/test_mfa_register_request_schema.py`<br>`backend/libs/accounts/services/test_mfa_enrolment_service.py`<br>`backend/tests/api/test_mfa_enrolment_api.py` |
| TC-LGN01-009-S01 | security | `backend/libs/accounts/services/test_mfa_enrolment_service.py`<br>`backend/libs/accounts/services/test_mfa_secret_cipher_service.py`<br>`backend/tests/api/test_mfa_enrolment_api.py` |
| TC-LGN01-009-S02 | security | `backend/libs/accounts/services/test_mfa_enrolment_service.py` |
| TC-LGN01-010-E01 | end to end | `backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-E02 | end to end | `backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-E03 | end to end | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/apps/admin_api/schemas/auth/test_reset_request_schema.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-E04 | end to end | `backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-J01 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/apps/admin_api/schemas/auth/test_reset_request_schema.py`<br>`backend/libs/accounts/enums/test_reset_request_enum.py` |
| TC-LGN01-010-J02 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/enums/test_reset_request_enum.py` |
| TC-LGN01-010-J03 | unit | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py` |
| TC-LGN01-010-P01 | API | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-S02 | security | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py` |
| TC-LGN01-010-S03 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-010-S04 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_request_service.py` |
| TC-LGN01-011-E01 | end to end | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/apps/admin_api/schemas/auth/test_approve_reset_schema.py`<br>`backend/libs/accounts/errors/test_reset_errors.py`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts`<br>`frontend/src/features/approvals/types/resetRequests.types.test.ts` |
| TC-LGN01-011-E02 | end to end | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-011-E03 | end to end | `backend/libs/accounts/services/test_reset_approval_service.py`<br>`frontend/src/app/(console)/reset-requests/page.test.tsx`<br>`frontend/src/features/approvals/components/ResetRequestsRoute/ResetRequestsRoute.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx` |
| TC-LGN01-011-E04 | end to end | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py` |
| TC-LGN01-011-E05 | end to end | `backend/libs/accounts/services/test_reset_approval_service.py` |
| TC-LGN01-011-E20 | end to end | `frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-011-E21 | end to end | `frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-011-E22 | end to end | `frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-011-J01 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/apps/admin_api/schemas/auth/test_approve_reset_schema.py`<br>`backend/libs/accounts/policies/test_approver_rule_policy.py`<br>`frontend/src/app/(console)/reset-requests/page.test.tsx`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/components/ResetRequestsRoute/ResetRequestsRoute.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-011-J02 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py`<br>`backend/libs/accounts/services/test_reset_list_service.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts`<br>`frontend/src/features/approvals/types/resetRequests.types.test.ts` |
| TC-LGN01-011-J03 | unit | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_list_service.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx` |
| TC-LGN01-011-J04 | unit | `frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx` |
| TC-LGN01-011-J05 | unit | `backend/libs/accounts/services/test_reset_list_service.py` |
| TC-LGN01-011-J20 | unit | `frontend/tests/e2e/reset-requests.spec.ts` |
| TC-LGN01-011-P01 | API | `backend/libs/accounts/repositories/reset_request/test_reset_request_repository.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`frontend/src/features/approvals/hooks/useOpenRequests.test.tsx` |
| TC-LGN01-011-P02 | API | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py` |
| TC-LGN01-011-P03 | API | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py` |
| TC-LGN01-011-S01 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/policies/test_approver_rule_policy.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`frontend/src/features/approvals/services/resetRequests.service.test.ts` |
| TC-LGN01-011-S02 | security | `backend/apps/admin_api/routers/auth/test_reset_requests_router.py`<br>`backend/libs/accounts/policies/test_approver_rule_policy.py`<br>`backend/libs/accounts/services/test_reset_approval_service.py`<br>`backend/libs/accounts/services/test_reset_list_service.py` |
| TC-LGN01-011-S03 | security | `backend/libs/accounts/services/test_auth_audit_service.py`<br>`frontend/src/features/approvals/components/ResetRequestsPage/ResetRequestsPage.test.tsx` |
| TC-LGN01-011-S04 | security | `backend/libs/accounts/services/test_reset_list_service.py` |
| TC-LGN01-013-S01 | security | `backend/apps/admin_api/dependencies/test_public_routes_dependency.py`<br>`backend/tests/security/test_route_inventory_admin_api.py` |
| TC-LGN01-013-S02 | security | `backend/apps/admin_api/dependencies/test_public_routes_dependency.py`<br>`backend/tests/security/test_route_inventory_admin_api.py` |
| TC-LGN01-014-P01 | API | `backend/apps/control_panel/test_main.py`<br>`backend/tests/security/test_create_super_admin_command.py` |
| TC-LGN01-014-P02 | API | `backend/tests/security/test_create_super_admin_command.py` |
| TC-LGN01-014-S01 | security | `backend/apps/control_panel/test_main.py`<br>`backend/tests/security/test_create_super_admin_command.py` |
| TC-LGN01-015-E01 | end to end | `frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/src/features/auth/types/auth.types.test.ts`<br>`frontend/src/features/auth/utils/authDoor.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-E02 | end to end | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/constants/auth.constants.test.ts`<br>`frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/src/features/auth/types/auth.types.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-E03 | end to end | `frontend/src/app/(public)/layout.test.tsx`<br>`frontend/src/app/(public)/login/page.test.tsx`<br>`frontend/src/components/layout/PublicShell/PublicShell.test.tsx`<br>`frontend/src/components/ui/Alert/Alert.test.tsx`<br>`frontend/src/components/ui/Button/Button.test.tsx`<br>`frontend/src/components/ui/Card/Card.test.tsx`<br>`frontend/src/components/ui/Input/Input.test.tsx`<br>`frontend/src/constants/addressMap.test.ts`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/proxy.test.ts`<br>`frontend/src/styles/hf-styles.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-J01 | unit | `frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/src/features/auth/types/auth.types.test.ts`<br>`frontend/src/features/auth/utils/authDoor.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-J02 | unit | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/constants/auth.constants.test.ts`<br>`frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-J03 | unit | `frontend/src/app/(public)/layout.test.tsx`<br>`frontend/src/app/(public)/login/page.test.tsx`<br>`frontend/src/components/layout/PublicShell/PublicShell.test.tsx`<br>`frontend/src/components/ui/Alert/Alert.test.tsx`<br>`frontend/src/components/ui/Button/Button.test.tsx`<br>`frontend/src/components/ui/Card/Card.test.tsx`<br>`frontend/src/components/ui/Input/Input.test.tsx`<br>`frontend/src/constants/addressMap.test.ts`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/proxy.test.ts`<br>`frontend/src/styles/hf-styles.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-J40 | unit | `frontend/tests/e2e/root-address.spec.ts` |
| TC-LGN01-015-S01 | security | `frontend/src/features/auth/components/AttemptsLeftNotice/AttemptsLeftNotice.test.tsx`<br>`frontend/src/features/auth/components/SignInPage/SignInPage.test.tsx`<br>`frontend/src/features/auth/constants/auth.constants.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-015-S02 | security | `frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/tests/e2e/sign-in.spec.ts` |
| TC-LGN01-016-E01 | end to end | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx`<br>`frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/src/features/auth/schemas/codeSchema.test.ts`<br>`frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E02 | end to end | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx`<br>`frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/src/features/auth/hooks/useSignIn.test.ts`<br>`frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E03 | end to end | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E04 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E05 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E06 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E07 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E08 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E09 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E10 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-E11 | end to end | `frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-016-J01 | unit | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/src/features/auth/schemas/codeSchema.test.ts` |
| TC-LGN01-016-J02 | unit | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/LoginRoute/LoginRoute.test.tsx`<br>`frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx` |
| TC-LGN01-016-J03 | unit | `frontend/src/features/auth/components/CodeStep/CodeStep.test.tsx`<br>`frontend/src/features/auth/components/SixDigitInput/SixDigitInput.test.tsx`<br>`frontend/src/features/auth/hooks/useCodeSignIn.test.ts` |
| TC-LGN01-016-S01 | security | `frontend/src/features/auth/hooks/useCodeSignIn.test.ts`<br>`frontend/src/features/auth/types/auth.types.test.ts`<br>`frontend/tests/e2e/code-step.spec.ts` |
| TC-LGN01-017-E03 | end to end | `frontend/tests/e2e/account-locked.spec.ts` |
| TC-LGN01-017-E04 | end to end | `frontend/tests/e2e/account-locked.spec.ts` |
| TC-LGN01-017-J01 | unit | `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.test.tsx` |
| TC-LGN01-017-J02 | unit | `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.test.tsx` |
| TC-LGN01-017-J03 | unit | `frontend/src/features/auth/components/AccountLockedNotice/AccountLockedNotice.test.tsx` |
| TC-LGN01-017-J04 | unit | `backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-017-J05 | unit | `backend/apps/admin_api/composition/test_tenant_composition.py` |
| TC-LGN01-017-S01 | security | `backend/libs/accounts/services/test_failed_attempt_service.py` |
| TC-LGN01-017-S02 | security | `backend/apps/admin_api/composition/test_tenant_composition.py` |
| TC-LGN01-018-E01 | end to end | `frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/src/features/auth/schemas/setPasswordSchema.test.ts`<br>`frontend/src/features/auth/utils/linkTokenUtil.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-E02 | end to end | `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useLinkCheck.test.ts`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-E03 | end to end | `frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-J01 | unit | `frontend/src/app/(public)/set-password/page.test.tsx`<br>`frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useLinkCheck.test.ts`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/src/features/auth/schemas/setPasswordSchema.test.ts`<br>`frontend/src/features/auth/utils/linkTokenUtil.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-J02 | unit | `frontend/src/features/auth/components/LinkInvalidNotice/LinkInvalidNotice.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useLinkCheck.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-J03 | unit | `frontend/src/app/(public)/set-password/page.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordRoute/SetPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useLinkCheck.test.ts`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-018-P01 | API | `backend/tests/postgres/test_credential_journey_on_postgres.py` |
| TC-LGN01-018-S01 | security | `backend/tests/postgres/test_credential_journey_on_postgres.py`<br>`frontend/src/features/auth/components/PasswordRuleHint/PasswordRuleHint.test.tsx`<br>`frontend/src/features/auth/components/SetPasswordPage/SetPasswordPage.test.tsx`<br>`frontend/src/features/auth/hooks/useSetPassword.test.ts`<br>`frontend/src/features/auth/schemas/setPasswordSchema.test.ts`<br>`frontend/src/features/auth/utils/linkTokenUtil.test.ts`<br>`frontend/tests/e2e/set-password.spec.ts` |
| TC-LGN01-019-E01 | end to end | `backend/apps/admin_api/utils/test_platform_admin_seed_util.py`<br>`frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-E02 | end to end | `frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-E03 | end to end | `frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-E04 | end to end | `frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-E05 | end to end | `frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-E06 | end to end | `frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-019-J01 | unit | `backend/apps/admin_api/utils/test_platform_admin_seed_util.py`<br>`frontend/src/app/(public)/set-up-app/page.test.tsx`<br>`frontend/src/features/auth/components/QrCodeImage/QrCodeImage.test.tsx`<br>`frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.test.tsx`<br>`frontend/src/features/auth/components/SecondFactorSetupRoute/SecondFactorSetupRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useMfaSetup.test.ts` |
| TC-LGN01-019-S01 | security | `backend/apps/admin_api/utils/test_platform_admin_seed_util.py`<br>`frontend/src/features/auth/components/QrCodeImage/QrCodeImage.test.tsx`<br>`frontend/src/features/auth/components/SecondFactorSetupPage/SecondFactorSetupPage.test.tsx`<br>`frontend/src/features/auth/hooks/useMfaSetup.test.ts`<br>`frontend/tests/e2e/second-factor-setup.spec.ts` |
| TC-LGN01-020-E01 | end to end | `frontend/src/features/auth/hooks/useResetRequest.test.ts`<br>`frontend/src/features/auth/schemas/resetRequestSchema.test.ts`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-E02 | end to end | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-J01 | unit | `frontend/src/app/(public)/forgot-password/page.test.tsx`<br>`frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/src/features/auth/components/ForgotPasswordRoute/ForgotPasswordRoute.test.tsx`<br>`frontend/src/features/auth/hooks/useResetRequest.test.ts`<br>`frontend/src/features/auth/schemas/resetRequestSchema.test.ts`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-J02 | unit | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/src/features/auth/components/ForgotPasswordRoute/ForgotPasswordRoute.test.tsx`<br>`frontend/src/features/auth/schemas/resetRequestSchema.test.ts`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-J03 | unit | `frontend/src/app/(public)/forgot-password/page.test.tsx`<br>`frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-J04 | unit | `frontend/src/app/(public)/forgot-password/page.test.tsx`<br>`frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-020-P01 | API | `frontend/src/features/auth/hooks/useResetRequest.test.ts` |
| TC-LGN01-020-S01 | security | `frontend/src/features/auth/components/ForgotPasswordPage/ForgotPasswordPage.test.tsx`<br>`frontend/src/features/auth/hooks/useResetRequest.test.ts`<br>`frontend/tests/e2e/forgot-password.spec.ts` |
| TC-LGN01-021-E01 | end to end | `backend/apps/admin_api/routers/auth/test_me_router.py`<br>`frontend/src/components/layout/ConsoleShell/ConsoleShell.test.tsx`<br>`frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx`<br>`frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.test.tsx`<br>`frontend/src/lib/api-rewrites.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E02 | end to end | `frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx`<br>`frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.test.tsx`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E03 | end to end | `frontend/src/app/(public)/session-ended/page.test.tsx`<br>`frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E04 | end to end | `frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E05 | end to end | `frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E06 | end to end | `frontend/src/features/auth/hooks/useSignOut.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-E07 | end to end | `frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-J01 | unit | `backend/apps/admin_api/routers/auth/test_me_router.py`<br>`frontend/src/app/(console)/layout.test.tsx`<br>`frontend/src/app/(public)/session-ended/page.test.tsx`<br>`frontend/src/components/layout/ConsoleShell/ConsoleShell.test.tsx`<br>`frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx`<br>`frontend/src/features/auth/hooks/useSessionRefresh.test.ts`<br>`frontend/src/features/auth/hooks/useSignOut.test.ts`<br>`frontend/src/features/console/components/ComingSoonPage/ComingSoonPage.test.tsx`<br>`frontend/src/features/console/components/ConsoleLayoutRoute/ConsoleLayoutRoute.test.tsx`<br>`frontend/src/features/console/constants/consoleNav.test.ts`<br>`frontend/src/lib/api-rewrites.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-021-P01 | API | `backend/apps/admin_api/routers/auth/test_me_router.py` |
| TC-LGN01-021-S01 | security | `frontend/src/app/(public)/login/page.test.tsx`<br>`frontend/src/features/auth/components/SessionExpiredNotice/SessionExpiredNotice.test.tsx`<br>`frontend/src/features/console/constants/consoleNav.test.ts`<br>`frontend/src/proxy.test.ts`<br>`frontend/tests/e2e/console-shell.spec.ts`<br>`frontend/tests/e2e/session-expired.spec.ts` |
| TC-LGN01-022-P01 | API | `backend/tests/postgres/test_recovery_on_postgres.py` |
| TC-LGN01-023-J01 | unit | `backend/scripts/test_make_test_pack.py` |
| TC-LGN01-023-J02 | unit | `backend/scripts/test_make_test_pack.py` |
| TC-LGN01-023-J03 | unit | `backend/scripts/test_make_test_pack.py` |
