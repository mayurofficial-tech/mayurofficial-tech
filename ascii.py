# photo -> ascii_dark.txt / ascii_light.txt
import sys, cv2, numpy as np
img=cv2.imread(sys.argv[1])
img0h,img0w=img.shape[:2]
img=img[int(img.shape[0]*.14):int(img.shape[0]*.92), int(img.shape[1]*.14):int(img.shape[1]*.84)]
h,w=img.shape[:2]
mask=np.zeros((h,w),np.uint8); b=np.zeros((1,65)); f=np.zeros((1,65))
mask[:]=cv2.GC_PR_BGD
def P(pts): return (np.array(pts)*[img0w,img0h]-[int(img0w*.14),int(img0h*.14)]).astype(np.int32)
head=P([(.26,.30),(.32,.19),(.50,.165),(.65,.21),(.71,.35),(.72,.50),(.66,.62),(.55,.70),(.40,.68),(.30,.58),(.25,.45)])
body=P([(.36,.62),(.64,.64),(.70,.70),(.92,.79),(.99,1),(0,1),(0,.84),(.30,.70)])
cv2.fillPoly(mask,[head,body],cv2.GC_PR_FGD)
for p in (head,body):
    core=np.zeros((h,w),np.uint8); cv2.fillPoly(core,[p],1)
    mask[cv2.erode(core,np.ones((31,31),np.uint8))>0]=cv2.GC_FGD
cv2.grabCut(img,mask,None,b,f,5,cv2.GC_INIT_WITH_MASK)
m=((mask==1)|(mask==3)).astype(np.float32)
g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
g=cv2.createCLAHE(2.0,(8,8)).apply(g)
g=cv2.addWeighted(g,1.6,cv2.GaussianBlur(g,(0,0),6),-0.6,0)
W=72; H=int(W*h/w*0.55)
g=(255*(g/255.0)**0.75).astype(np.uint8)
g=cv2.resize(g,(W,H),interpolation=cv2.INTER_AREA)/255.0
m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)
ramp=".:-=+*#%@"
for name,v in (("dark",g),("light",1-g)):
    rows=["".join(ramp[int(min(v[y,x],.999)*len(ramp))] if m[y,x]>.5 else " " for x in range(W)) for y in range(H)]
    open(f"ascii_{name}.txt","w").write("\n".join(rows))
print(H)
