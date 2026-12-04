"""Deterministic source-crop/mask preparation; no synthesized artwork."""
from pathlib import Path
import hashlib, json, shutil, urllib.request, urllib.parse
from datetime import datetime, timezone
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[5]
SOURCE = REPO / 'videos/2026-11-23-vingroup-75-ty/r02/references/user-supplied'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def boundary_connected(candidate):
    _, labels = cv2.connectedComponents(candidate.astype('uint8'), connectivity=8)
    ids = np.unique(np.concatenate([labels[0], labels[-1], labels[:,0], labels[:,-1]]))
    return np.isin(labels, ids[ids != 0])
def save_rgba(rgb, alpha, path):
    Image.fromarray(np.dstack([rgb, alpha]).astype('uint8')).save(path)

def main():
    for d in ['originals', 'fonts/baloo2', 'fonts/montserrat', 'qa']:
        (ROOT/d).mkdir(parents=True, exist_ok=True)
    originals=[]
    for p in sorted(SOURCE.iterdir()):
        if p.is_file():
            dest=ROOT/'originals'/p.name
            shutil.copy2(p,dest)
            assert sha(p)==sha(dest)
            originals.append({'path':str(dest.relative_to(ROOT)), 'source':str(p.relative_to(REPO)), 'sha256':sha(dest)})

    rgb=np.array(Image.open(ROOT/'originals/cu-den-canonical.png').convert('RGB'))
    bg=rgb[0,0].astype(float)
    delta=rgb.astype(float)-bg
    solid_bg=np.max(np.abs(delta),axis=2)<=3
    yy,xx=np.indices(rgb.shape[:2])
    # The supplied lantern glow follows this source-space matte line.
    glow_color=np.array([255.,214.,96.])
    alpha_guess=np.clip(delta[:,:,0]/(glow_color[0]-bg[0]),0,1)
    predicted=bg+alpha_guess[:,:,None]*(glow_color-bg)
    art_palette=np.array([[217,169,58],[192,142,34],[255,240,184],[243,169,58]])
    protected_art=np.min(np.max(np.abs(rgb.astype(float)[:,:,None,:]-art_palette),axis=3),axis=2)<=6
    warm=(rgb[:,:,0]>rgb[:,:,1])&(rgb[:,:,1]>rgb[:,:,2])
    glow_candidate=((np.max(np.abs(rgb-predicted),axis=2)<=4)|warm)&(xx>=525)&(yy>=365)&~protected_art
    exterior=boundary_connected(solid_bg|glow_candidate)
    alpha=np.full(rgb.shape[:2],255,dtype='uint8')
    alpha[exterior]=0
    partial=exterior & glow_candidate & ~solid_bg
    alpha[partial]=np.round(alpha_guess[partial]*255).astype('uint8')
    out=rgb.copy()
    a=alpha[partial].astype(float)/255
    out[partial]=np.clip((rgb[partial]-(1-a[:,None])*bg)/a[:,None],0,255).round().astype('uint8')
    out[alpha==0]=0
    save_rgba(out,alpha,ROOT/'cu-den-canonical-transparent.png')
    Image.fromarray(alpha).save(ROOT/'qa/cu-den-alpha.png')
    assert np.all(alpha[~exterior]==255)
    assert np.array_equal(out[~exterior],rgb[~exterior])
    owl_bbox=Image.fromarray(alpha).getbbox()
    Image.open(ROOT/'cu-den-canonical-transparent.png').crop(owl_bbox).save(ROOT/'cu-den-canonical-transparent-tight.png')

    # Pillow box: left/top inclusive, right/bottom exclusive; native source pixels.
    box=(1695,790,1850,927)
    crop=Image.open(ROOT/'originals/scene-identity-reference.jpg').convert('RGB').crop(box)
    crop.save(ROOT/'ova-logo-source-crop.png')
    logo=np.array(crop)
    dark=(logo[:,:,0]<35)&(logo[:,:,1]<65)&(logo[:,:,2]<100)
    removed=boundary_connected(dark)
    # Include enclosed dark counters in the mark; never recolor retained cyan pixels.
    logo_alpha=np.where(dark,0,255).astype('uint8')
    save_rgba(logo,logo_alpha,ROOT/'ova-logo-source-crop-transparent.png')
    Image.fromarray(logo_alpha).save(ROOT/'qa/ova-logo-alpha.png')

    fonts=[]
    specs=[('baloo2','c13390277dfb1fcc7415d84ef7ef9cfc1e52f8c1','Baloo2[wght].ttf',[(700,'Baloo2-Bold.ttf'),(800,'Baloo2-ExtraBold.ttf')]),
           ('montserrat','26975696d3c3e450ebae6be2da3f2b86ad65500e','Montserrat[wght].ttf',[(900,'Montserrat-Black.ttf')])]
    sample='SỰ THẬT ẨN GIẤU • Cú Đèn • 75 TỶ / NGÀY'
    for family,commit,filename,instances in specs:
        folder=ROOT/'fonts'/family
        downloads=[]
        for name in [filename,'OFL.txt','METADATA.pb','upstream_info.md']:
            url=f'https://raw.githubusercontent.com/google/fonts/{commit}/ofl/{family}/{urllib.parse.quote(name)}'
            path=folder/name
            if not path.exists():
                req=urllib.request.Request(url,headers={'User-Agent':'OVA-asset-preparation/1.0'})
                path.write_bytes(urllib.request.urlopen(req,timeout=60).read())
            downloads.append({'path':str(path.relative_to(ROOT)),'url':url,'sha256':sha(path)})
        font=TTFont(folder/filename)
        names=font['name']
        axes=[{'tag':ax.axisTag,'min':ax.minValue,'default':ax.defaultValue,'max':ax.maxValue} for ax in font['fvar'].axes]
        missing=[c for c in set(sample) if not c.isspace() and ord(c) not in font.getBestCmap()]
        assert not missing,missing
        derived=[]
        for weight,name in instances:
            instance=instantiateVariableFont(font,{'wght':weight},inplace=False,updateFontNames=True)
            instance.save(folder/name)
            derived.append({'path':str((folder/name).relative_to(ROOT)),'weight':weight,'sha256':sha(folder/name),'kind':'local static instance from preserved official variable font'})
        fonts.append({'family':names.getDebugName(16) or names.getDebugName(1),'version':names.getDebugName(5),'commit':commit,'axes':axes,'license':'SIL Open Font License 1.1; see adjacent OFL.txt','downloads':downloads,'static_instances':derived,'sample_missing_glyphs':missing})

    sheet=Image.new('RGB',(1500,1100))
    draw=ImageDraw.Draw(sheet)
    label_font=ImageFont.truetype(str(ROOT/'fonts/montserrat/Montserrat-Black.ttf'),24)
    baloo=ImageFont.truetype(str(ROOT/'fonts/baloo2/Baloo2-ExtraBold.ttf'),36)
    for col,(name,bgcol) in enumerate([('CREAM','#FFF3D6'),('NAVY','#0B1A30')]):
        x=col*750
        draw.rectangle((x,0,x+749,1099),fill=bgcol)
        ink='#152F52' if col==0 else '#FFF3D6'
        draw.text((x+24,18),f'{name} / NEW CANONICAL OWL',font=label_font,fill=ink)
        owl=Image.open(ROOT/'cu-den-canonical-transparent.png')
        owl.thumbnail((620,620),Image.Resampling.LANCZOS)
        sheet.paste(owl,(x+45,50),owl)
        draw.text((x+24,690),'OVA: native source-crop derivative',font=label_font,fill=ink)
        mark=Image.open(ROOT/'ova-logo-source-crop-transparent.png')
        sheet.paste(mark,(x+28,735),mark)
        large=mark.resize((310,274),Image.Resampling.NEAREST)
        sheet.paste(large,(x+270,735),large)
        draw.text((x+24,1015),'SỰ THẬT ẨN GIẤU • Cú Đèn',font=baloo,fill=ink)
        draw.text((x+24,1060),'75 TỶ / NGÀY',font=label_font,fill=ink)
    sheet.save(ROOT/'qa/contact-sheet-cream-navy.png')

    manifest={'created_utc':datetime.now(timezone.utc).isoformat(),'scope':'Asset/branding preparation only for Vingroup r02; no thumbnails or film edits',
      'originals':originals,
      'owl':{'source':'originals/cu-den-canonical.png','source_size':[900,900],'outputs':['cu-den-canonical-transparent.png','cu-den-canonical-transparent-tight.png'],'tight_crop_xyxy':owl_bbox,'background_rgb':bg.tolist(),'method':'OpenCV 8-connected exterior mask, max RGB deviation <=3; exterior lantern glow matte-line tolerance 4 or warm R>G>B, x>=525/y>=365; protect source gold artwork palette within max-channel distance 6. Partial pixels unmatted against original navy using red-channel alpha. Internal eyes and gold rings opaque and source-identical.','protected_art_palette_rgb':art_palette.tolist(),'glow_matte_rgb':glow_color.tolist(),'opaque_pixels':int((alpha==255).sum()),'partial_pixels':int(((alpha>0)&(alpha<255)).sum()),'transparent_pixels':int((alpha==0).sum())},
      'ova_logo':{'source':'originals/scene-identity-reference.jpg','source_size':[1920,1080],'crop_xyxy_exclusive':box,'outputs':['ova-logo-source-crop.png','ova-logo-source-crop-transparent.png'],'classification':'Source crop derivative of the supplied OVA cyan logo; not a registered original or trademark-verified asset','method':'Native-resolution untouched crop; dark RGB <[35,65,100] removed including enclosed counters; retained pixel RGB unchanged','boundary_connected_dark_pixels':int(removed.sum()),'license':'User-supplied reference; independent ownership, trademark status and redistribution rights not verified'},
      'fonts':fonts,'existing_font':'Be Vietnam Pro remains available in cinematic/src/economy-story/fonts; not modified',
      'limits':['Original image/reference rights not independently verified; OFL applies to downloaded fonts only.','Raster JPEG logo retains source compression, limited native resolution and baked edge colors; no redrawing, invented mark, recoloring or vector reconstruction.','Owl glow alpha is estimated from source-space color mixing; not an original layered master.','Visual contact-sheet inspection and pixel checks do not constitute film or thumbnail approval.','No thumbnail options created; parent handles photography and later 1280x720 thumbnails.']}
    manifest['outputs']=[{'path':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in sorted(ROOT.rglob('*')) if p.is_file() and 'originals' not in p.parts and p.name not in ['manifest.json']]
    (ROOT/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'root':str(ROOT),'owl_bbox':owl_bbox,'fonts':[(f['family'],f['version']) for f in fonts],'outputs':len(manifest['outputs'])},ensure_ascii=False))
if __name__=='__main__': main()
