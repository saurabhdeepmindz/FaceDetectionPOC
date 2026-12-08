"""
@file     tests/security/resource_catalog_util.py
@module   Platform security
@description
  ResourceCatalog resources; uncovered. Builds the list from the generated OpenAPI file and resources.json; uncovered lists a resource with no negative test.
  In plain words: ResourceCatalog resources; uncovered. Builds the list from the generated OpenAPI file and resources.json; uncovered lists a resource with no negative test. Bodies are TODO steps; /dev fills them in.
@author   Project team
@version  0.1.0
@lld      EPIC-API-09
@lld-file docs/modules/API/lld/EPIC-API-09/LLD-EPIC-API-09-nfr-and-acceptance-v0.1.md
@pseudo-source docs/modules/API/lld/EPIC-API-09/pseudo-code/tests/security/resource_catalog_util.py
@lld-synced v0.1
@status   pseudo
@story    US-API09-009
@subtask  ST-API09-009-BE-01
"""

class ResourceCatalog:
    """
    @class ResourceCatalog
    @story US-API09-009
    @subtask ST-API09-009-BE-01
    @owasp A01 AC-SEC-API-09-04
    In plain words: part of ResourceCatalog resources; uncovered. Builds the list from the generated OpenAPI file and resources.json; uncovered lists a resource with no negative test.
    @dependencies none
    Class RTM: US-API09-009 | ST-API09-009-BE-01 | no contract | A01 AC-SEC-API-09-04
    """

    def run(self):
        """
        @method ResourceCatalog.run
        @story US-API09-009
        """
        # TODO: One negative cross-tenant test exists for every resource (read, change, delete)
        raise NotImplementedError

class TestResourceCatalogUtil:
    """
    @class TestResourceCatalogUtil
    @story US-API09-009
    @subtask ST-API09-009-BE-01
    In plain words: the tests of this piece; written first, they fail until /dev builds the code.
    """

    def test_tc_api09_009_s01(self):
        """
        @tc TC-API09-009-S01
        @story US-API09-009
        """
        # TODO: arrange the data (test database only), act, assert the refusal or result the LLD names
        raise NotImplementedError

