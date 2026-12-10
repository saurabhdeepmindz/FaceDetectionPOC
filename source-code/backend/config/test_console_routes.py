"""
@file     config/test_console_routes.py
@module   Access control
@description  Tests of ConsoleRoutes.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-002
@subtask  ST-LGN01-002-BE-07
"""
from config.console_routes import ConsoleRoutes
from libs.accounts import AdminRole


class TestConsoleRoutes:
    def test_every_role_lands_on_a_page_it_may_open(self):
        """@tc TC-LGN01-002-J01"""
        for role in AdminRole:
            assert ConsoleRoutes.landing_for(role) in ConsoleRoutes.pages_for(role)

    def test_platform_and_tenant_pages_do_not_mix(self):
        """@tc TC-LGN01-002-J01"""
        assert not set(ConsoleRoutes.pages_for(AdminRole.PLATFORM_SUPPORT)) & set(ConsoleRoutes.pages_for(AdminRole.TENANT_ADMIN))

    def test_viewer_has_no_user_list_and_unknown_role_has_nothing(self):
        """@tc TC-LGN01-002-J01"""
        assert "/users" in ConsoleRoutes.pages_for(AdminRole.TENANT_ADMIN) and "/users" not in ConsoleRoutes.pages_for(AdminRole.TENANT_VIEWER)
        assert ConsoleRoutes.landing_for(99) is None and ConsoleRoutes.pages_for(99) == ()

    def test_the_reports_page_is_for_the_tenant_administrator_only(self):
        """@tc TC-API06-001-J43"""
        assert "/reports" in ConsoleRoutes.pages_for(AdminRole.TENANT_ADMIN)
        for role in (AdminRole.TENANT_VIEWER, AdminRole.PLATFORM_SUPER_ADMIN, AdminRole.PLATFORM_SUPPORT):
            assert "/reports" not in ConsoleRoutes.pages_for(role)
