# foto HD (750x1000, fundo branco) -> 600x720 no creme do site, sem recorte serrilhado:
# na borda o creme entra por multiplicação; por dentro a cor original fica intacta
import cv2,numpy as np,base64
M={'yara_tous':83320,'ameerati':78528,'sakeena':85094,'sabah_garden':136843,'mayar_natural':89759,'victoria':102906,'delilah_blanc':109599,'light_blue':104985,'watani_purple':78247,'noble_blush':98937,'floratta_red':54609,'floratta_flores':46933,'luna_forca':73002,'kaiak_ultra_f':54303,'una_brilho':98413,'obsessed':79356,
'dylan_blue_f':47459,'crystal_emerald':115545,'terre_hermes':17,'barenia':96428,'barenia_intense':111208,'barenia_pleine':135912,'yara_hd':76880,'dior_homme_parfum':101016}
BG=np.array([226,236,243],np.float32);T=[]
for k,n in M.items():
    im=cv2.imread(f'h{n}.jpg');H,W=im.shape[:2]
    p=cv2.copyMakeBorder(im,2,2,2,2,cv2.BORDER_CONSTANT,value=(255,)*3);mk=np.zeros((H+6,W+6),np.uint8)
    cv2.floodFill(p,mk,(0,0),0,(4,)*3,(4,)*3,cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    fg=(mk[3:-3,3:-3]==0).astype(np.uint8);fg=cv2.morphologyEx(fg,cv2.MORPH_CLOSE,np.ones((9,9)))
    c,_=cv2.findContours(fg,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);m=np.zeros_like(fg)
    for q in c:
        if cv2.contourArea(q)>1500:cv2.drawContours(m,[q],-1,1,-1)
    d=cv2.distanceTransform(m,2,5);a=cv2.GaussianBlur(np.clip((d-4)/10,0,1),(0,0),2)[...,None]
    f=im.astype(np.float32);f=np.where(m[...,None]>0,f,np.where(f.min(2,keepdims=True)>244,255,f))
    o=f*a+(f*BG/255)*(1-a)
    ys,xs=np.where(m>0);y0,y1,x0,x1=max(ys.min()-3,0),ys.max()+4,max(xs.min()-3,0),xs.max()+4;o=o[y0:y1,x0:x1]
    s=min(636/o.shape[0],516/o.shape[1]);o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    C=np.tile(BG,(720,600,1)).astype(np.float32);h,w=o.shape[:2];yy=(720-h)//2;xx=(600-w)//2;C[yy:yy+h,xx:xx+w]=o;C=C.clip(0,255).astype(np.uint8)
    ok,j=cv2.imencode('.jpg',C,[1,92]);open(f'{k}_b64.txt','w').write(base64.b64encode(j).decode());T.append(C);print(k,round(s,2),len(j)//1024,'KB')
for i in(0,12):cv2.imwrite(f'n{i}.jpg',np.vstack([np.hstack([cv2.resize(t,(330,396),interpolation=3) for t in T[i+r:i+r+6]]) for r in(0,6)]))
