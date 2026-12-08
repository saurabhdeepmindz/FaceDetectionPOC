"""
@file     scripts/test_render_openapi_page.py
@module   API documentation
@description
  Unit test of the static Swagger page: one self-contained page with both API files inside, a menu, and no call
  to an outside address (every script and style is a local file).
  In plain words: the page opens offline, shows both APIs and loads nothing from the internet.
@author   Deepmindz
@version  0.1.0
@lld      EPIC-SEC-01
@lld-synced v0.1
@status   built
@story    US-SEC01-026
@subtask  SW-3
"""
import re

from scripts.export_openapi import export_all
from scripts.render_openapi_page import render_page


class TestRenderOpenapiPage:
    def _page(self, tmp_path):
        export_all(tmp_path)
        return render_page(tmp_path).read_text(encoding="utf-8")

    def test_page_holds_both_apis_and_a_menu(self, tmp_path):
        page = self._page(tmp_path)
        assert "FaceDetectAPI admin API" in page and "FaceDetectAPI recognition API" in page
        assert 'id="menu"' in page

    def test_scripts_and_styles_are_local_files(self, tmp_path):
        page = self._page(tmp_path)
        refs = re.findall(r'(?:src|href)="([^"]+)"', page)
        assert refs and all(not r.startswith(("http://", "https://", "//")) for r in refs)
        assert "vendor/swagger-ui-bundle.js" in refs

    def test_no_closing_script_tag_can_leak_out_of_the_inline_data(self, tmp_path):
        page = self._page(tmp_path)
        assert page.count("</script>") == page.count("<script")
