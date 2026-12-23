import sys,json
from pathlib import Path
B=Path('d:/Saurabh Verma/COE/FaceDetectionPOC/source-code/backend'); sys.path.insert(0,str(B))
M=Path('d:/Saurabh Verma/COE/FaceDetectionPOC/source-code/models')
from libs.ml_runtime.services.model_integrity_service import ModelIntegrityService
from libs.ml_runtime.services.yunet_face_detector_service import YuNetFaceDetectorService
from libs.ml_runtime.services.landmark_head_pose_service import LandmarkHeadPoseService
from libs.ml_runtime.services.solvepnp_head_pose_service import SolvePnpHeadPoseService
from libs.ml_runtime.services.face_crop_live_person_service import FaceCropLivePersonService
from libs.ml_runtime.services.low_light_enhancer_service import LowLightEnhancerService
from libs.ml_runtime.services.opencv_image_decoder_service import OpenCvImageDecoderService
from libs.ml_runtime.services.opencv_picture_stats_service import OpenCvPictureStatsService
from libs.pipeline.services.image_figures_service import ImageFiguresService
integ=ModelIntegrityService(M/'models.manifest.json',M)
det=YuNetFaceDetectorService(M/'face_detection_yunet_2023mar.onnx',integ)
pose=SolvePnpHeadPoseService(LandmarkHeadPoseService())
live=FaceCropLivePersonService(det,(M/'MiniFASNetV2.onnx',M/'MiniFASNetV1SE.onnx'),integ,low_light=LowLightEnhancerService(),dim_below=None) if False else None
from config.liveness import LivenessSettings
d=LivenessSettings()
live=FaceCropLivePersonService(det,(M/'MiniFASNetV2.onnx',M/'MiniFASNetV1SE.onnx'),integ,low_light=LowLightEnhancerService() if d.low_light_enabled else None,dim_below=d.low_light_face_brightness)
fig=ImageFiguresService(det,pose,OpenCvPictureStatsService())
dec=OpenCvImageDecoderService(max_side=1280)
mp=json.load(open('map.json'))
class _W:
    def __init__(s,rows): s.r=rows
    def cell(s,r,c): return s.r[r-1][c-1]
C=json.load(open('cells.json')); wb={k:_W(v) for k,v in C.items()}
def go(path):
    try:
        im=dec.decode(open(path,'rb').read())
        f=fig.measure(im); sc=live.score(im)
        fs=sorted(f.faces,key=lambda z:-z.height_pct); m=fs[0] if fs else None
        return dict(w=im.width,h=im.height,faces=len(fs),second=fs[1].height_pct if len(fs)>1 else 0,hpct=m and m.height_pct,hpx=m and m.height_px,off=m and m.center_offset_pct,yaw=m and m.yaw,pitch=m and m.pitch,roll=m and m.roll,sharp=f.sharpness,bright=f.brightness,real=sc.real_score,lowlight=getattr(sc,'low_light',None))
    except Exception as e: return dict(err=str(e)[:80])
rows=[]
E=C['Enrollment - Errors']
for r in E[1:]:
    v=go('orig/enrol_%s.jpg'%r[2]); v.update(kind='enrol',ds=r[1],person=r[2],code=r[5],photo=r[11]); rows.append(v)
S=C['Search - Errors']
for r in S[1:]:
    v=go('orig/probe_%s.jpg'%r[2]); v.update(kind='search_probe',ds=r[1],person=r[2],code=r[5],result=r[4],sim=r[8],found=r[9],same=r[12]); rows.append(v)
    v=go('orig/enrolled_%s.jpg'%r[2]); v.update(kind='search_enrolled',ds=r[1],person=r[2]); rows.append(v)
json.dump(rows,open('results_orig.json','w'))
print(len(rows),sum('err' in r for r in rows))
