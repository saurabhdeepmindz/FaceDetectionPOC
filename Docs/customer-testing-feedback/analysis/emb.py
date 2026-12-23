import sys,json
from pathlib import Path
sys.path.insert(0,'d:/Saurabh Verma/COE/FaceDetectionPOC/source-code/backend')
M=Path('d:/Saurabh Verma/COE/FaceDetectionPOC/source-code/models')
import numpy as np
from libs.ml_runtime.services.model_integrity_service import ModelIntegrityService
from libs.ml_runtime.services.yunet_face_detector_service import YuNetFaceDetectorService
from libs.ml_runtime.services.auraface_embedder_service import AuraFaceEmbedderService
from libs.ml_runtime.services.aligned_face_embedder_service import AlignedFaceEmbedderService
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService
integ=ModelIntegrityService(M/'models.manifest.json',M)
det=YuNetFaceDetectorService(M/'face_detection_yunet_2023mar.onnx',integ)
emb=AlignedFaceEmbedderService(det,AuraFaceEmbedderService(M/'glintr100.onnx',integ,model_version='x'))
dec=OpenCvImageDecoderService(max_side=1280)
out={}
for kind in ('enrol','probe','enrolled'):
    import glob
    for f in glob.glob(f'orig/{kind}_*.jpg'):
        k=Path(f).stem
        try:
            e=emb.embed(dec.decode(open(f,'rb').read())); v=np.asarray(getattr(e,'vector',getattr(e,'values',e)),dtype=float).ravel(); out[k]=(v/np.linalg.norm(v)).tolist()
        except Exception as ex: out[k]=None
json.dump(out,open('emb.json','w')); print(len(out),sum(v is None for v in out.values()))
