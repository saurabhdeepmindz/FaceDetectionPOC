#!/usr/bin/env bash
# Downloads the four model files next to this script and checks each against models.manifest.json (R78). Safe to run again.
set -euo pipefail
cd "$(dirname "$0")"
get() { # file url
  [ -f "$1" ] || curl -fSL -o "$1" "$2"
  want=$(python -c "import json,sys; print({m['file']:m['sha256'] for m in json.load(open('models.manifest.json'))['models']}['$1'])")
  have=$(sha256sum "$1" | cut -d' ' -f1)
  [ "$want" = "$have" ] || { echo "CHECKSUM MISMATCH: $1" >&2; rm -f "$1"; exit 1; }
  echo "ok  $1"
}
get face_detection_yunet_2023mar.onnx https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx
get MiniFASNetV2.onnx https://github.com/yakhyo/face-anti-spoofing/releases/download/weights/MiniFASNetV2.onnx
get MiniFASNetV1SE.onnx https://github.com/yakhyo/face-anti-spoofing/releases/download/weights/MiniFASNetV1SE.onnx
get glintr100.onnx https://huggingface.co/fal/AuraFace-v1/resolve/main/glintr100.onnx
