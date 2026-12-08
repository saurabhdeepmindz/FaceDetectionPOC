"""
@file     apps/admin_api/dependencies/test_public_routes_dependency.py
@module   Access control
@description
  Tests of PublicRouteList.
  In plain words: exact entries only.
@author   Project team
@version  0.1.0
@lld      EPIC-LGN-01
@pseudo-source none
@lld-synced v0.1
@status   built
@story    US-LGN01-013
@subtask  ST-LGN01-013-BE-02
@contract -
"""
import pytest

from apps.admin_api.dependencies.public_routes_dependency import PublicRouteList


class TestPublicRouteList:
    def test_the_written_list_is_public(self):
        """@tc TC-LGN01-013-S01"""
        assert all(PublicRouteList.is_public(m, p) for m, p in PublicRouteList.paths())

    @pytest.mark.parametrize("method,path", [("GET", "/admin/v1/auth/login"), ("POST", "/admin/v1/auth/login/"), ("POST", "/ADMIN/v1/auth/login"),
                                             ("POST", "/admin/v1/auth/logout"), ("POST", "/admin/v1/tenants"), ("POST", "/admin/v1/auth/login?x=1"),
                                             (None, "/admin/v1/auth/login"), ("POST", None), ("POST", "/admin/v1/auth/../tenants")])
    def test_anything_else_is_guarded(self, method, path):
        """@tc TC-LGN01-013-S01"""
        assert PublicRouteList.is_public(method, path) is False

    def test_the_method_case_does_not_matter(self):
        """@tc TC-LGN01-013-S01"""
        assert PublicRouteList.is_public("post", "/admin/v1/auth/login") is True

    def test_logout_is_not_public(self):
        """@tc TC-LGN01-013-S02"""
        assert ("POST", "/admin/v1/auth/logout") not in PublicRouteList.paths()
