"""
@file     libs/accounts/policies/test_return_path_policy.py
@module   Access control
@description  Tests of ReturnPathPolicy.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-06
"""
import pytest

from config.console_routes import ConsoleRoutes
from libs.accounts.enums.admin_role_enum import AdminRole
from libs.accounts.policies.return_path_policy import ReturnPathPolicy

POLICY = ReturnPathPolicy(ConsoleRoutes.landing_for, ConsoleRoutes.pages_for)


class TestReturnPathPolicy:
    def test_a_page_the_role_may_open_is_used(self):
        """@tc TC-LGN01-002-P01"""
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN, "/employees") == "/employees"
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN, "/employees/123?tab=faces") == "/employees/123?tab=faces"

    def test_no_return_page_or_a_page_of_another_role_gives_the_landing_page(self):
        """@tc TC-LGN01-002-J01"""
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN) == "/dashboard"
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN, "/platform/tenants") == "/dashboard"
        assert POLICY.choose_redirect(AdminRole.TENANT_VIEWER, "/users") == "/dashboard"
        assert POLICY.choose_redirect(AdminRole.PLATFORM_SUPPORT, "/employees") == "/platform/overview"

    @pytest.mark.parametrize("bad", ["https://evil.example/employees", "//evil.example", r"/\evil", "employees", "/employees/../platform/tenants",
                                     "/employees/%2e%2e/x", "/employees\r\nSet-Cookie: a=b", "javascript:alert(1)", "/" + "a" * 200, 7, ""])
    def test_open_redirects_and_odd_paths_give_the_landing_page(self, bad):
        """@tc TC-LGN01-002-S04"""
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN, bad) == "/dashboard"

    def test_a_page_name_that_only_starts_like_an_allowed_page_is_refused(self):
        """@tc TC-LGN01-002-S04"""
        assert POLICY.choose_redirect(AdminRole.TENANT_ADMIN, "/employees-secret") == "/dashboard"

    def test_unknown_role_has_no_landing_page(self):
        """@tc TC-LGN01-002-S04"""
        assert POLICY.choose_redirect(99, "/employees") is None
