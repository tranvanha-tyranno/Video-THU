"""Prepare and package the full, explicitly authorized hybrid Vingroup remake."""
import json,hashlib,re,shutil,subprocess,sys
from pathlib import Path
import imageio_ffmpeg
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]
PROJECT=ROOT/'workflows/reference-video/cinematic'
B=ROOT/'videos/2026-11-23-vingroup-75-ty/r06-hybrid-full'
SOURCE=ROOT/'videos/2026-11-23-vingroup-75-ty/r04'
FF=imageio_ffmpeg.get_ffmpeg_exe()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(name,a):
 p=B/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8')
def prepare():
 B.mkdir(parents=True,exist_ok=True)
 plan=json.loads((SOURCE/'timeline.json').read_text(encoding='utf8'))
 original={k:plan[k] for k in ['fps','durationFrames','scenes']}
 plan['revision']='r06-hybrid-full';plan.pop('shots',None);plan.pop('assets',None)
 save('timeline.json',plan)
 pub=PROJECT/'public/vingroup-hybrid-film';pub.mkdir(exist_ok=True);shutil.copy2(B/'timeline.json',pub/'timeline.json')
 scripts=[PROJECT/'src/vingroup-hybrid/index.tsx',*sorted((PROJECT/'src/vingroup-hybrid-film').glob('*.tsx'))]
 files=set()
 for p in scripts:
  text=p.read_text(encoding='utf8')
  for name in re.findall(r'file="([\w.-]+)"',text):files.add(name)
 # Includes report-image names and standalone JSX media names; resolves from provenance manifest.
 manifest=json.loads((SOURCE/'assets/manifest.json').read_text(encoding='utf8'))
 safe=PROJECT/'public/vingroup-real/vf8-side-safe.jpg'
 parent=PROJECT/'public/vingroup-real/vf8-side.jpg'
 Image.open(parent).crop((600,80,1536,520)).save(safe,quality=95)
 manifest['vf8-side-safe']={**manifest['vf8-side'],'id':'vf8-side-safe','file':safe.name,'sha256':digest(safe),'derivedFromFile':'vf8-side.jpg','derivedFromSHA256':digest(parent),'additionalCropPixels':[600,80,1536,520],'reason':'Exclude rear V emblem, VINFAST lettering and background dish wordmark; preserve raw source and prior asset.'}
 row=PROJECT/'public/vingroup-real/payables-row.png';page=PROJECT/'public/vingroup-real/cash-page.png'
 im=Image.open(page);im.crop((8,425,im.width-10,466)).save(row)
 manifest['payables-row']={**manifest['cash-page'],'id':'payables-row','file':row.name,'sha256':digest(row),'derivedFromFile':'cash-page.png','derivedFromSHA256':digest(page),'additionalCropPixels':[8,425,im.width-10,466],'role':'Exact cash-flow adjustment row11, 65.255.311 million VND; not the 70.748.727 CFO total.'}
 selected={k:v for k,v in manifest.items() if k in files or v.get('file') in files}
 selected.update({k:manifest[k] for k in ['expense','paid','support','cash-page']})
 needed={v['file'] for v in selected.values()}|{'owl.png','final-mix.wav','BeVietnamPro-Bold.ttf','Baloo2-ExtraBold.ttf'}
 used=[]
 for f in sorted(needed):
  p=PROJECT/'public/vingroup-real'/f;assert p.exists(),p
  used.append({'file':f,'sha256':digest(p)})
 assert digest(PROJECT/'public/vingroup-real/final-mix.wav')==digest(ROOT/'videos/2026-11-23-vingroup-75-ty/r02/audio/final-mix.wav')
 save('asset-manifest.json',selected);save('render-assets.json',used)
 save('qa/timing-lock.json',{'fps':plan['fps'],'durationFrames':plan['durationFrames'],'durationSeconds':plan['durationFrames']/plan['fps'],'sceneCount':len(plan['scenes']),'exactScenesSameAsR04':original['scenes']==plan['scenes'],'exactMixSHA256':digest(PROJECT/'public/vingroup-real/final-mix.wav'),'approvedProofSceneIds':['u09','u19','u25'],'newTTS':False,'timeStretch':False})
 lines=['# Ghi công tư liệu — Vingroup hybrid đầy đủ','','Tư liệu kho là minh họa hành động, không phải giao dịch/cơ sở Vingroup. Ảnh có tên tài sản cung cấp bối cảnh, không chứng minh dòng tiền. Không dùng media hay logo từ phim OVA6mẫu.','']
 for k,a in selected.items():
  if a['kind'] in ['video','photo']:
   lines.append(f"- **{a['file']}** — {a.get('creator','xem receipt nguồn')}. [Nguồn]({a.get('sourceURL','')}); [{a.get('license','xem manifest')}]({a.get('licenseURL','')}). Cắt/crop; chi tiết trong asset-manifest.json.")
 lines+=['','Các ảnh CommonsCC BY-SA4.0và crop/resize tương ứng giữ cùng giấy phép; xem từng mục trongmanifest. Không gán license này cho tài sản khác. Tài liệu tài chính: bản hợp nhất soát xét6T2025trong ../research/. Cú Đèn: tài sản người dùng. Voice/mix: chính các take r02đã chọn, không tạo mới.']
 (B/'ASSET-CREDITS.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
 snapshot()
 print('PREPARED',len(plan['scenes']),'scenes',plan['durationFrames'],'frames',len(needed),'assets',flush=True)
def snapshot():
 files=[PROJECT/'src/vingroup-hybrid/index.tsx',PROJECT/'src/vingroup-clarity/common.tsx',PROJECT/'src/vingroup-hybrid-film-entry.tsx',*sorted((PROJECT/'src/vingroup-hybrid-film').glob('*.tsx')),PROJECT/'scripts/render-vingroup-hybrid-full.mjs',ROOT/'workflows/reference-video/vingroup_hybrid_full.py']
 rows=[]
 for p in files:
  if not p.exists():continue
  rel=p.relative_to(ROOT);out=B/'source'/rel;out.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,out);rows.append({'path':str(rel),'sha256':digest(p)})
 save('source-snapshot.json',rows)
def mux():
 (B/'exports').mkdir(exist_ok=True)
 for key,name in [('main','Vingroup-hybrid-16x9.mp4'),('square','Vingroup-hybrid-1x1.mp4')]:
  if len(sys.argv)>2 and key!=sys.argv[2]:continue
  picture=B/'renders'/f'{key}-picture-full.mp4'
  if not picture.exists():continue
  out=B/'exports'/name
  subprocess.run([FF,'-y','-v','error','-i',str(picture),'-i',str(PROJECT/'public/vingroup-real/final-mix.wav'),'-map','0:v:0','-map','1:a:0','-c:v','copy','-c:a','aac','-b:a','256k','-t','440.2','-movflags','+faststart',str(out)],check=True)
  print('MUXED',name,flush=True)
 snapshot()
def repair_main():
 plan=json.loads((B/'timeline.json').read_text(encoding='utf8'));selected={'u02','u18','u22','u24','u26','u29'};folder=B/'renders/repair-parts';folder.mkdir(exist_ok=True)
 src=B/'renders/main-picture-first-pass.mp4';assert src.exists()
 parts=[];cursor=0;ledger=[]
 def extract(first,last):
  if last<=first:return
  out=folder/f'original-{first}-{last}.mp4'
  if not out.exists():subprocess.run([FF,'-y','-v','error','-i',str(src),'-vf',f'trim=start_frame={first}:end_frame={last},setpts=PTS-STARTPTS,setsar=1','-an','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-r','30','-video_track_timescale','90000',str(out)],check=True)
  parts.append(out)
 for s in plan['scenes']:
  if s['id'] not in selected:continue
  start=round(s['start']*30);end=start+round(s['duration']*30);extract(cursor,start)
  patch=B/'renders'/f"main-repair-{s['id']}.mp4";assert patch.exists(),patch
  parts.append(patch);ledger.append({'scene':s['id'],'firstFrame':start,'endExclusive':end,'repairFile':str(patch),'reason':'Independent/self review: mechanism/readability/identity correction; exact narration preserved'});cursor=end
 extract(cursor,plan['durationFrames'])
 normalized=[]
 for p in parts:
  out=folder/('normalized-'+p.name)
  subprocess.run([FF,'-y','-v','error','-i',str(p),'-map','0:v:0','-c','copy','-an','-video_track_timescale','90000',str(out)],check=True);normalized.append(out)
 listing=folder/'concat.txt';listing.write_text('\n'.join("file '"+p.resolve().as_posix()+"'" for p in normalized)+'\n',encoding='utf8')
 subprocess.run([FF,'-y','-v','error','-f','concat','-safe','0','-i',str(listing),'-an','-c','copy','-movflags','+faststart',str(B/'renders/main-picture-full.mp4')],check=True)
 save('qa/repair-ledger.json',{'repairedScenes':ledger,'source':str(src),'partTimescale':90000,'outsideScope':'Original decoded frames reencoded at scene-exact boundaries, no narration/caption/timing changes; H264 pixel noise may differ after reencode','square':'Full square rerender required because essential-text layout changed across all scenes.'});print('REPAIRED MAIN',flush=True)
if __name__=='__main__':{'prepare':prepare,'mux':mux,'snapshot':snapshot,'repair-main':repair_main}[sys.argv[1]]()
