"""
@file     scripts/gate_image_provenance.py
@module   Configuration and delivery
@description
  Release image carries the pipeline build id and the reviewed commit.
  In plain words: a release image is accepted only when its labels show that the pipeline built it and
  which reviewed commit it came from; an image without them is not released.
@author   Project team
@version  0.1.0
@lld      EPIC-SEC-01
@lld-file docs/modules/SEC/lld/EPIC-SEC-01/LLD-EPIC-SEC-01-security-baseline-v0.1.md
@pseudo-source docs/modules/SEC/lld/EPIC-SEC-01/pseudo-code/scripts/gate_image_provenance.py
@lld-synced v0.1
@status   built
@story    US-SEC01-024
@subtask  ST-SEC01-024-BE-03
"""
import json
import re
import sys
from pathlib import Path

BUILD_ID_LABEL = "fdapi.pipeline.build-id"
COMMIT_LABEL = "fdapi.reviewed-commit"
BUILD_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
COMMIT = re.compile(r"^[0-9a-f]{40}$")


class ImageProvenanceGate:
    """
    @class ImageProvenanceGate
    @story US-SEC01-024
    @subtask ST-SEC01-024-BE-03
    @owasp A08 AC-SEC-PLT-43
    In plain words: release image carries the pipeline build id and the reviewed commit.
    @dependencies none
    Class RTM: US-SEC01-024 | ST-SEC01-024-BE-03 | no contract | A08 AC-SEC-PLT-43
    """

    def verify(self, image_labels) -> list[str]:
        """
        @method ImageProvenanceGate.verify
        @story US-SEC01-024
        The release image carries the pipeline build id and the reviewed commit; an image without them
        is not released (uses image labels). Returns the findings; an empty list means the image may go.
        """
        if not isinstance(image_labels, dict):
            return ["image-provenance: the image labels are not readable"]
        found = []
        build_id = image_labels.get(BUILD_ID_LABEL)
        if not isinstance(build_id, str) or not BUILD_ID.fullmatch(build_id):
            found.append(f"image-provenance: label {BUILD_ID_LABEL} is missing or not a pipeline build id")
        commit = image_labels.get(COMMIT_LABEL)
        if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
            found.append(f"image-provenance: label {COMMIT_LABEL} is missing or not a full commit id")
        return found


def main(argv: list[str]) -> int:
    try:
        labels = json.loads(Path(argv[1]).read_text(encoding="utf-8")) if len(argv) > 1 else None
    except (OSError, ValueError):
        labels = None
    findings = ImageProvenanceGate().verify(labels)
    for line in findings:
        print(line)
    print("Image provenance gate: FAIL" if findings else "Image provenance gate: PASS")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
