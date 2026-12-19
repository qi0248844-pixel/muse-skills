#!/usr/bin/env python3
"""v12 refinements over v11:
- gentler mode filtering (5x1 + 3x2) so belt/cuff pattern gaps survive
- color draft: fold streaks inside robe/red removed (they are line art);
  ink detail inside gold repainted as brown pattern shapes (medallion cross,
  cloud swirls, cuff squiggle, crown emblem)
- line art: stronger ink gap bridging; hair strand extraction inside hair;
  stray small components removed"""
import cv2, numpy as np
from scipy import ndimage

SRC="/home/hatch/workspace/user/files/3204294C-1951-4557-BB95-20D5F495D1E9-photo-9790F1A4-C2AC-42A8-B12A-BDFA61D621F1.jpg"
OUT="/home/hatch/workspace/proactivity/line-color-extract-v11/hanwudi20"
PALETTE=[("cream",(243,234,217)),("skin",(230,193,164)),("ink",(42,35,32)),
 ("robe",(60,50,44)),("red",(147,54,43)),("gold",(176,122,63)),("brown",(138,90,51))]
CREAM,SKIN,INK,ROBE,RED,GOLD,BROWN=range(7)

def load_smooth():
    img=cv2.imread(SRC)
    img=cv2.resize(img,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
    for _ in range(3): img=cv2.bilateralFilter(img,9,45,9)
    return cv2.GaussianBlur(img,(3,3),0.6)

def quantize(img):
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2Lab).astype(np.float32)
    pal_bgr=np.array([(b,g,r) for _,(r,g,b) in PALETTE],np.uint8)
    pal_lab=cv2.cvtColor(pal_bgr.reshape(1,-1,3),cv2.COLOR_BGR2Lab).reshape(-1,3).astype(np.float32)
    w=np.array([0.75,1.0,1.0],np.float32); flat=lab.reshape(-1,3)
    d=np.stack([np.sum(((flat-p)*w)**2,axis=1) for p in pal_lab],axis=1)
    return np.argmin(d,axis=1).astype(np.int32).reshape(lab.shape[:2])

def mode_filter(labels,n,ks,iters=1):
    for _ in range(iters):
        counts=[cv2.blur((labels==i).astype(np.float32),(ks,ks)) for i in range(n)]
        labels=np.argmax(np.stack(counts,axis=0),axis=0).astype(np.int32)
    return labels

def cleanup_components(labels,max_area=60):
    out=labels.copy()
    for lab in np.unique(labels):
        comp=(labels==lab).astype(np.uint8)
        nn,cc,stats,_=cv2.connectedComponentsWithStats(comp,8)
        for i in range(1,nn):
            if stats[i,cv2.CC_STAT_AREA]<=max_area:
                m=cc==i; dil=cv2.dilate(m.astype(np.uint8),np.ones((5,5),np.uint8))>0
                neigh=out[dil&~m]
                if len(neigh):
                    vals,cnts=np.unique(neigh,return_counts=True); out[m]=vals[np.argmax(cnts)]
    return out

def stroke_mask(img):
    v=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)[:,:,2]
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2Lab).astype(np.float32); L=lab[:,:,0]
    win=11; local_v=cv2.blur(v,(win,win))
    strong=((v.astype(np.int16)<local_v.astype(np.int16)-18)&(v<210))
    weak=((v.astype(np.int16)<local_v.astype(np.int16)-7)&(v<228))
    local_lab=cv2.blur(lab,(win,win)); dist=np.linalg.norm(lab-local_lab,axis=2)
    weak=weak|((dist>14)&(L<local_lab[:,:,0]+2))
    bh=cv2.morphologyEx(v,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    strong=strong|((bh>22)&(v<210)); weak=weak|strong
    n,labels=cv2.connectedComponents(weak.astype(np.uint8),8)
    sl=np.unique(labels[strong]); keep=np.isin(labels,sl[sl>0]).astype(np.uint8)
    # bridge gaps up to ~8px, keep slender via guard
    closed=cv2.morphologyEx(keep,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    guard=cv2.dilate(keep,np.ones((3,3),np.uint8),iterations=2)
    keep=((closed==1)&(guard==1)).astype(np.uint8)
    n,labels,stats,_=cv2.connectedComponentsWithStats(keep,8)
    out=np.zeros_like(keep)
    for i in range(1,n):
        if stats[i,cv2.CC_STAT_AREA]>=25: out[labels==i]=1
    return out

def hair_strands(img,labels):
    """Interior hair strands in the source are soft shading strokes; pixel
    extraction turns them into scribble, so no interior strand lines are
    added. Hairline and hair outline come from label boundaries + ink."""
    h,w=labels.shape
    return np.zeros((h,w),np.uint8)

def thin(img):
    """Zhang-Suen thinning (numpy)."""
    img=(img>0).astype(np.uint8)
    def neighbours(y,x,I):
        return [I[y-1,x],I[y-1,x+1],I[y,x+1],I[y+1,x+1],I[y+1,x],I[y+1,x-1],I[y,x-1],I[y-1,x-1]]
    changed=True
    while changed:
        changed=False
        for step in (0,1):
            P2=np.roll(img,1,axis=0); P3=np.roll(np.roll(img,1,axis=0),-1,axis=1)
            P4=np.roll(img,-1,axis=1); P5=np.roll(np.roll(img,-1,axis=0),-1,axis=1)
            P6=np.roll(img,-1,axis=0); P7=np.roll(np.roll(img,-1,axis=0),1,axis=1)
            P8=np.roll(img,1,axis=1); P9=np.roll(np.roll(img,1,axis=0),1,axis=1)
            nbrs=[P2,P3,P4,P5,P6,P7,P8,P9]
            B=sum(nbrs)
            seq=nbrs+[P2]
            A=np.zeros_like(img)
            for i in range(8): A+=((seq[i]==0)&(seq[i+1]==1)).astype(np.uint8)
            if step==0: cond=(P2*P4*P6==0)&(P4*P6*P8==0)
            else: cond=(P2*P4*P8==0)&(P2*P6*P8==0)
            m=(img==1)&(B>=2)&(B<=6)&(A==1)&cond
            m[0,:]=m[-1,:]=m[:,0]=m[:,-1]=False
            if m.any(): img[m]=0; changed=True
    return img

def bridge_endpoints(ink,labels,BH):
    """Connect collinear fold-line endpoints inside garment regions."""
    garment=((labels==ROBE)|(labels==RED)).astype(np.uint8)
    filled=cv2.morphologyEx(garment,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
    interior=cv2.erode(filled,np.ones((9,9),np.uint8))>0
    skel=thin(ink)
    # endpoints: skeleton px with exactly one 8-neighbor
    kern=np.ones((3,3),np.uint8); kern[1,1]=0
    cnt=cv2.filter2D(skel,-1,kern)
    eps=np.argwhere((skel==1)&(cnt==1)&interior)
    print("endpoints in garment:",len(eps))
    pts=[(int(y),int(x)) for y,x in eps]
    def tangent(y,x):
        win=skel[max(0,y-12):y+13,max(0,x-12):x+13]
        ys,xs=np.nonzero(win)
        if len(ys)<3: return None
        v=np.array([ys.mean()-(min(y,12)),xs.mean()-(min(x,12))],float)
        n=np.linalg.norm(v)
        return v/n if n>1e-6 else None
    out=ink.copy(); used=set()
    for i,(y1,x1) in enumerate(pts):
        if i in used: continue
        t1=tangent(y1,x1)
        if t1 is None: continue
        best=None
        for j,(y2,x2) in enumerate(pts):
            if j==i or j in used: continue
            dy,dx=y2-y1,x2-x1; d=(dy*dy+dx*dx)**0.5
            if d<12 or d>70: continue
            v=np.array([dy,dx],float)/d
            if abs(np.dot(v,t1))<0.6: continue
            t2=tangent(y2,x2)
            if t2 is None or abs(np.dot(v,t2))<0.6: continue
            # path must stay in garment/interior or on ink
            ts=np.linspace(0,1,int(d))
            ys=(y1+dy*ts).astype(int); xs=(x1+dx*ts).astype(int)
            ok=np.mean(interior[ys,xs]|(ink[ys,xs]>0))
            if ok<0.85: continue
            # evidence: weak blackhat response should persist along the gap
            mid=(ts>0.2)&(ts<0.8)
            if mid.sum()<4: continue
            if BH[ys[mid],xs[mid]].mean()<3.0: continue
            if best is None or d<best[0]: best=(d,j,y2,x2)
        if best:
            _,j,y2,x2=best
            cv2.line(out,(x1,y1),(x2,y2),1,3)
            used.add(i); used.add(j)
    print("bridged pairs:",len(used)//2)
    return out

def canny_detail(img,region_mask,lo=25,hi=80,min_area=80):
    gray=cv2.GaussianBlur(cv2.cvtColor(img,cv2.COLOR_BGR2GRAY),(5,5),0)
    e=((cv2.Canny(gray,lo,hi)>0)&region_mask).astype(np.uint8)
    n,labels,stats,_=cv2.connectedComponentsWithStats(e,8)
    out=np.zeros_like(e)
    for i in range(1,n):
        if stats[i,cv2.CC_STAT_AREA]>=min_area: out[labels==i]=1
    return cv2.dilate(out,np.ones((3,3),np.uint8),iterations=1)

def neighbor_majority(labels,mask):
    dil=cv2.dilate(mask.astype(np.uint8),np.ones((7,7),np.uint8))>0
    neigh=labels[dil&~mask]
    if len(neigh)==0: return None,None
    vals,cnts=np.unique(neigh,return_counts=True)
    order=np.argsort(-cnts)
    return vals[order],cnts[order]/cnts.sum()

def hair_region(labels):
    """Hair masses = dark (INK|ROBE) components in the head zone that are
    separate from the robe body. Hair pixels often quantize to ROBE, so
    INK alone fragments the mass."""
    h,w=labels.shape
    dark=((labels==INK)|(labels==ROBE)).astype(np.uint8)
    n,cc,stats,_=cv2.connectedComponentsWithStats(dark,8)
    reg=np.zeros_like(dark)
    for i in range(1,n):
        a=stats[i,cv2.CC_STAT_AREA]; y=stats[i,cv2.CC_STAT_TOP]; hh=stats[i,cv2.CC_STAT_HEIGHT]
        if 4000<=a<=90000 and y<h*0.12 and y+hh<h*0.24:
            reg[cc==i]=1
    reg=cv2.morphologyEx(reg,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8))
    flood=reg.copy(); mask=np.zeros((h+2,w+2),np.uint8)
    cv2.floodFill(flood,mask,(0,0),2)
    reg=((reg==1)|(flood==0)).astype(np.uint8)
    return reg

def refine_color(labels,ink):
    out=labels.copy()
    # 1) thin ink/brown/red streaks inside robe or red = fold lines -> garment color
    for lab in (INK,BROWN,RED,GOLD):
        comp=(out==lab).astype(np.uint8)
        nn,cc,stats,_=cv2.connectedComponentsWithStats(comp,8)
        for i in range(1,nn):
            a=stats[i,cv2.CC_STAT_AREA]
            if a>4000: continue
            m=cc==i
            # thinness: max distance-transform < 5px means stroke-like
            dt=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
            if dt.max()>=5: continue
            vals,frac=neighbor_majority(out,m)
            if vals is None: continue
            top=vals[0]
            if top in (ROBE,RED) and frac[0]>0.55 and lab!=top:
                # protect gold trim strips: gold strokes bordered by robe+red both sides
                if lab==GOLD and len(vals)>1 and vals[1] in (ROBE,RED) and frac[1]>0.25:
                    continue
                out[m]=top
    # 2) ink detail inside gold = pattern -> repaint brown (medallion cross,
    #    cloud swirls, cuff squiggle, crown emblem lines)
    gold_mask=(out==GOLD)
    gold_dil=cv2.dilate(gold_mask.astype(np.uint8),np.ones((3,3),np.uint8))>0
    feat=(ink==1)&gold_dil
    # only where the ink is surrounded by gold, not on gold's outer edge
    gold_er=cv2.erode(gold_mask.astype(np.uint8),np.ones((5,5),np.uint8))>0
    feat2=(ink==1)&(cv2.dilate(gold_er.astype(np.uint8),np.ones((5,5),np.uint8))>0)
    out[feat2]=BROWN
    # 3) fold streaks: INK/BROWN pixels deep inside robe/red interior are
    #    fold lines (line art) -> garment color. Erosion protects edges,
    #    gold pattern (GOLD label) and belt motif are untouched.
    garment=((out==ROBE)|(out==RED)).astype(np.uint8)
    filled=cv2.morphologyEx(garment,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
    interior=cv2.erode(filled,np.ones((11,11),np.uint8),iterations=1)>0
    # protect pattern zones: fold pixels sit in plain garment, pattern
    # detail sits next to gold. Require distance from gold + garment-majority
    dist_gold=cv2.distanceTransform((out!=GOLD).astype(np.uint8),cv2.DIST_L2,5)
    gfrac=cv2.blur(garment.astype(np.float32),(35,35))
    target=interior&((out==INK)|(out==BROWN))&(dist_gold>8)&(gfrac>0.5)
    for _pass in range(2):
        garment=((out==ROBE)|(out==RED)).astype(np.uint8)
        filled=cv2.morphologyEx(garment,cv2.MORPH_CLOSE,np.ones((17,17),np.uint8))
        interior=cv2.erode(filled,np.ones((11,11),np.uint8),iterations=1)>0
        dist_gold=cv2.distanceTransform((out!=GOLD).astype(np.uint8),cv2.DIST_L2,5)
        gfrac=cv2.blur(garment.astype(np.float32),(35,35))
        target=interior&((out==INK)|(out==BROWN))&(dist_gold>8)&(gfrac>0.5)
        if not target.any(): break
        gmask=garment>0
        _,ginds=ndimage.distance_transform_edt(~gmask,return_indices=True)
        glab=out[ginds[0],ginds[1]]
        out[target]=glab[target]
    # 3b) thin INK/BROWN components surrounded by garment (fold remnants
    #     near gold edges that pixel rules protect) -> garment color.
    #     Pattern detail is surrounded by gold instead, so it survives.
    for lab in (INK,BROWN):
        comp=(out==lab).astype(np.uint8)
        nn,cc,stats,_=cv2.connectedComponentsWithStats(comp,8)
        for i in range(1,nn):
            a=stats[i,cv2.CC_STAT_AREA]
            if a>2500: continue
            m=cc==i
            dt=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
            bw=stats[i,cv2.CC_STAT_WIDTH]; bhh=stats[i,cv2.CC_STAT_HEIGHT]
            elong=max(bw,bhh)/max(1,min(bw,bhh))
            if dt.max()>=5 and elong<2.2: continue
            vals,frac=neighbor_majority(out,m)
            if vals is None: continue
            gold_frac=frac[vals==GOLD].sum() if (vals==GOLD).any() else 0.0
            if vals[0] in (ROBE,RED) and frac[0]>0.6 and gold_frac<0.2:
                out[m]=vals[0]
    # 4) unify hair mass: ROBE/BROWN shading patches inside hair -> ink
    hairreg=cv2.erode(hair_region(out),np.ones((5,5),np.uint8))>0
    out[hairreg&((out==ROBE)|(out==BROWN))]=INK
    # red speckles inside gold (cuff squiggle mis-assigned) -> brown
    comp=(out==RED).astype(np.uint8)
    nn,cc,stats,_=cv2.connectedComponentsWithStats(comp,8)
    for i in range(1,nn):
        if stats[i,cv2.CC_STAT_AREA]>3000: continue
        m=cc==i; vals,frac=neighbor_majority(out,m)
        if vals is not None and vals[0]==GOLD and frac[0]>0.5: out[m]=BROWN
    return out

def main():
    img=load_smooth(); h,w=img.shape[:2]
    labels=quantize(img)
    labels=mode_filter(labels,len(PALETTE),5,1)
    labels=mode_filter(labels,len(PALETTE),3,2)
    labels=cleanup_components(labels,60)
    labels=mode_filter(labels,len(PALETTE),3,1)
    labels=cleanup_components(labels,40)
    ink=stroke_mask(img)
    # fold enhancement: large-kernel blackhat catches faint fold lines on
    # dark robe / red panels that value-hysteresis misses in segments
    v=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)[:,:,2]
    bh=cv2.morphologyEx(v,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))
    garment=((labels==ROBE)|(labels==RED)).astype(np.uint8)
    interior=cv2.erode(garment,np.ones((7,7),np.uint8))>0
    fold=((bh>9)&interior&(v<190)).astype(np.uint8)
    fold=cv2.morphologyEx(fold,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    n,cc,stats,_=cv2.connectedComponentsWithStats(fold,8)
    fold_clean=np.zeros_like(fold)
    for i in range(1,n):
        a=stats[i,cv2.CC_STAT_AREA]; bw=stats[i,cv2.CC_STAT_WIDTH]; bhh=stats[i,cv2.CC_STAT_HEIGHT]
        if a>=120 and max(bw,bhh)>=50: fold_clean[cc==i]=1
    ink=((ink>0)|(fold_clean>0)).astype(np.uint8)
    labels=refine_color(labels,ink)
    labels=cleanup_components(labels,40)

    pal_bgr=np.array([(b,g,r) for _,(r,g,b) in PALETTE],np.uint8)
    color=pal_bgr[labels]; cv2.imwrite(OUT+"-coloronly.png",color)

    bnd=np.zeros((h,w),np.uint8)
    bnd[:-1,:]|=(labels[:-1,:]!=labels[1:,:]); bnd[:,:-1]|=(labels[:,:-1]!=labels[:,1:])
    bnd=cv2.dilate(bnd,np.ones((3,3),np.uint8),iterations=1)
    crown=np.zeros((h,w),bool); crown[:int(h*0.16),:]=True
    detail=canny_detail(img,crown,25,80,80)
    strands=hair_strands(img,labels)
    ink=bridge_endpoints(ink,labels,cv2.morphologyEx(cv2.cvtColor(img,cv2.COLOR_BGR2HSV)[:,:,2],cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))).astype(np.float32))
    line=((bnd>0)|(ink>0)|(detail>0)|(strands>0)).astype(np.uint8)
    line=cv2.morphologyEx(line,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
    n,cc,stats,_=cv2.connectedComponentsWithStats(line,8)
    clean=np.zeros_like(line)
    for i in range(1,n):
        a=stats[i,cv2.CC_STAT_AREA]
        bw=stats[i,cv2.CC_STAT_WIDTH]; bhh=stats[i,cv2.CC_STAT_HEIGHT]
        if a>=180 and not (bw<35 and bhh<35 and a<500): clean[cc==i]=1
    white=np.full((h,w,3),255,np.uint8); white[clean==1]=(0,0,0)
    cv2.imwrite(OUT+"-lineart.png",white)
    alpha=np.where(clean==1,255,0).astype(np.uint8)
    cv2.imwrite(OUT+"-lineart-transparent.png",np.dstack([np.zeros((h,w,3),np.uint8),alpha]))
    print("done line px",int(clean.sum()))

if __name__=="__main__": main()
