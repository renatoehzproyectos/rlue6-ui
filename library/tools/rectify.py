import sys,json,numpy as np
from PIL import Image
import cv2
def rectify(src,corners,out,W=1920,H=1080):
    im=cv2.imread(src); s=np.float32(corners); d=np.float32([[0,0],[W,0],[W,H],[0,H]])
    M=cv2.getPerspectiveTransform(s,d)
    r=cv2.warpPerspective(im,M,(W,H),flags=cv2.INTER_CUBIC); cv2.imwrite(out,r); return M.tolist()
if __name__=='__main__':
    src,out=sys.argv[1],sys.argv[2]; c=json.loads(sys.argv[3])
    print(rectify(src,c,out))
