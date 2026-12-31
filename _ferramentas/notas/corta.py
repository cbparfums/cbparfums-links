import numpy as np
from PIL import Image
from scipy import ndimage as nd
F={'/mnt/user-data/uploads/838c0cb1-image.png':['laranja','toranja','limao','pera','abacaxi','manga','maracuja','pessego','coco'],
   'folha2.png':['jasmim','rosa','iris','lavanda','flor_laranjeira','lirio','frutas_vermelhas','cereja','chocolate'],
   'folha3.png':['gengibre','cardamomo','pimenta_rosa','fava_tonka','ambar','patchouli','couro','menta','agua'],
   'folha4.png':['mel','figo','ameixa','gardenia','acafrao','violeta','pimenta_preta','vetiver','amendoa'],
   'folha5.png':['almiscar','lichia','peonia','jasmim_manga','anis','noz_moscada','tuberosa','geranio','fruta_milagre']}
for f,ns in F.items():
    a=np.asarray(Image.open(f).convert('RGB')).astype(float); m=a.max(2)
    lim=9
    bg=m<lim; lab,n=nd.label(bg); borda=set(lab[0])|set(lab[-1])|set(lab[:,0])|set(lab[:,-1]); borda.discard(0)
    # fundo ligado à borda + buracos grandes totalmente pretos
    fundo=np.isin(lab,list(borda))
    tam=nd.sum(bg,lab,range(1,n+1))
    ob=~fundo; ob=nd.binary_opening(ob,iterations=1)
    lo,k=nd.label(nd.binary_dilation(ob,iterations=6)); H,W=m.shape
    cel=[[] for _ in range(9)]
    for i,(cy,cx) in enumerate(nd.center_of_mass(ob,lo,range(1,k+1)),1):
        if (ob&(lo==i)).sum()<60: continue
        cel[int(cy//(H/3))*3+int(cx//(W/3))].append(i)
    for n_,ids in zip(ns,cel):
        mk=ob&np.isin(lo,ids)
        if n_ in('cereja','patchouli','menta','lavanda','cardamomo','jasmim','flor_laranjeira','acafrao'):
            vz=bg&nd.binary_dilation(mk,iterations=1); l2,k2=nd.label(bg&~fundo); t2=nd.sum(bg,l2,range(1,k2+1)); mk=nd.binary_fill_holes(mk)&~np.isin(l2,[j+1 for j,t in enumerate(t2) if t>60])
        if n_=='agua': al=np.clip(m/150,0,1)**.8*nd.binary_dilation(mk,iterations=2); rgb=np.where(al[...,None]>.02,a/np.maximum(al[...,None],.02),0).clip(0,255)
        elif n_=='almiscar':  # pelo branco: miolo opaco e fios soltos brancos com transparência
            g=nd.gaussian_filter(m,5); miolo=np.clip((g-85)/90,0,1); zona=nd.binary_dilation(mk,iterations=3)
            al=np.maximum(miolo,np.clip((m-8)/200,0,1)*.85)*zona
            sol=g>185; ix=nd.distance_transform_edt(~sol,return_distances=False,return_indices=True); cor=nd.gaussian_filter(a[ix[0],ix[1]],(4,4,0))
            t=np.clip((g-160)/60,0,1)[...,None]; det=a*.75+cor*.25
            rgb=(det*t+cor*(1-t)*np.clip(.93+.07*m/200,0,1)[...,None]).clip(0,255)
        elif n_=='vetiver': al=np.clip((m-12)/62,0,1)*nd.binary_dilation(mk,iterations=2); rgb=np.where(al[...,None]>.05,a/np.maximum(np.clip(al*1.15,0,1)[...,None],.35),0).clip(0,255)
        else:
            mk=nd.binary_fill_holes(mk) if n_ in('fava_tonka','chocolate','frutas_vermelhas','couro','pimenta_preta','figo','ameixa') else mk
            al=nd.gaussian_filter(nd.binary_erosion(mk,iterations=1).astype(float),.8); 
            # cor da borda puxada de dentro para não ficar risco preto
            dentro=nd.binary_erosion(mk,iterations=3); idx=nd.distance_transform_edt(~dentro,return_distances=False,return_indices=True)
            rgb=np.where((mk&~dentro)[...,None]|(~mk)[...,None],a[idx[0],idx[1]],a)
        ys,xs=np.where(al>.05); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        im=Image.fromarray(np.dstack([rgb,al*255]).astype('uint8')[y0:y1,x0:x1],'RGBA')
        L=max(im.size); q=Image.new('RGBA',(L,L)); q.paste(im,((L-im.width)//2,(L-im.height)//2)); q=q.resize((280,280),Image.LANCZOS); q.save(f'ing/{n_}.webp',quality=84,method=6)
import glob,os
for n in('baunilha','bergamota','cafe','canela','folha','maca','madeira','praline','tamara'):
    im=Image.open(n+'.webp').convert('RGBA'); L=max(im.size); q=Image.new('RGBA',(L,L)); q.paste(im,((L-im.width)//2,(L-im.height)//2)); q.resize((280,280),Image.LANCZOS).save(f'ing/{n}.webp',quality=84,method=6)
fs=sorted(glob.glob('ing/*.webp')); print(len(fs),sum(map(os.path.getsize,fs))//1024,'KB')
o=Image.new('RGB',(9*170,((len(fs)+8)//9)*170),'#F3ECE2')
for i,x in enumerate(fs): j=Image.open(x).resize((160,160)); o.paste(j,(i%9*170+5,i//9*170+5),j)
o.save('/tmp/ing.png')
