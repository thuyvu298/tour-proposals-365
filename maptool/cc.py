import numpy as np
from collections import deque
def components(mask):
    """4-connected components -> list of (ys, xs) arrays"""
    seen=np.zeros_like(mask,bool); H,W=mask.shape; out=[]
    for y0,x0 in zip(*np.nonzero(mask)):
        if seen[y0,x0]: continue
        q=deque([(y0,x0)]); seen[y0,x0]=True; ys=[];xs=[]
        while q:
            y,x=q.popleft(); ys.append(y); xs.append(x)
            for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                yy,xx=y+dy,x+dx
                if 0<=yy<H and 0<=xx<W and mask[yy,xx] and not seen[yy,xx]:
                    seen[yy,xx]=True; q.append((yy,xx))
        out.append((np.array(ys),np.array(xs)))
    return out
def teal_mask(im):
    r,g,b,a=[im[...,i].astype(int) for i in range(4)]
    return (a>100)&(b>110)&(g>90)&(r<100)&(b-r>60)
