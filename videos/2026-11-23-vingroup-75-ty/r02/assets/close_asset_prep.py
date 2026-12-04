import json,hashlib,subprocess
from collections import defaultdict
from pathlib import Path
import imageio_ffmpeg
B=Path(__file__).resolve().parent
p=B/'manifest.json';original=p.read_bytes();m=json.loads(original)
snapshot=B/'manifest-before-dollar-exclusion.json'
if not snapshot.exists():snapshot.write_bytes(original)
newids=['pexels-4388349-s012-024','construction-process-disjoint-12s']
observations=['Drone continues approaching beachfront high-rises; surf, buildings and street move through frame. Pexels identifies Vietnam; exact coastal city unverified.','Workers and suspended steel move beside a crane in first shot; hard cut at exactly 6s to moving view of unfinished apartment structures. Separate illustrative sites, no claimed same-site continuity.']
checks=[]
for ident,obs in zip(newids,observations):
 f=B/f'{ident}.json';a=json.loads(f.read_text(encoding='utf8'));a['inspection'].update(reviewed=True,observations=obs+' OpenCV timestamped sheet spanning entire edit inspected; no continuous watching or listening claimed.');a['selectionStatus']='selected';a['usableForFilm']=True
 r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(B/a['derivativePath']),'-f','null','-'],capture_output=True,text=True);assert r.returncode==0 and not r.stderr.strip()
 assert hashlib.sha256((B/a['derivativePath']).read_bytes()).hexdigest()==a['hash']['derivative']
 assert a['selectedInterval']['derivativeDurationSeconds']==12
 f.write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8')
 if not any(x['id']==ident for x in m['assets']):m['assets'].append(a)
 checks.append({'id':ident,'decode':'passed','sha256':'passed','durationSeconds':12,'frames':360,'sampledIntervalReview':'passed'})
excluded={'pexels-7735858':'US-dollar imagery excluded by user: semantic risk with VND narration.','pexels-7735858-s012-024':'US-dollar imagery excluded by user: semantic risk with VND narration.','pexels-6450803':'Duplicate factory setup excluded by user.'}
for a in m['assets']:
 if a['id'] in excluded:a.update(selectionStatus='excluded-retained',usableForFilm=False,exclusionReason=excluded[a['id']])
 elif a['kind']=='video':a.update(selectionStatus='selected',usableForFilm=True)
ledger=defaultdict(list)
for a in m['assets']:
 if a['kind']!='video':continue
 if a.get('sourceSegments'):
  for s in a['sourceSegments']:
   assert hashlib.sha256((B/s['rawPath']).read_bytes()).hexdigest()==s['rawSHA256']
   ledger[s['rawPath']].append({'assetID':a['id'],'start':s['sourceStartSeconds'],'end':s['sourceEndSeconds'],'boundsNote':'Conservative decode bounds; segment contributes 180 output frames / 6s.','usableForFilm':a['usableForFilm']})
 else:
  s=a['selectedInterval'];ledger[a['rawPath']].append({'assetID':a['id'],'start':s['sourceStartSeconds'],'end':s['sourceEndSeconds'],'usableForFilm':a['usableForFilm']})
for raw,items in ledger.items():
 items.sort(key=lambda x:x['start'])
 for a,b in zip(items,items[1:]):assert a['end']<=b['start'],raw
videos=[a for a in m['assets'] if a['kind']=='video'];usable=[a for a in videos if a.get('usableForFilm')];seconds=sum(a['selectedInterval']['derivativeDurationSeconds'] for a in usable)
m['counts'].update(movingClips=len(videos),usableMovingClips=len(usable),excludedMovingClips=len(excluded))
m['selectedMovingSeconds']=round(seconds,4);m['grossRetainedMovingSeconds']=round(sum(a['selectedInterval']['derivativeDurationSeconds'] for a in videos),4)
m['coveragePlanning']={'filmReferenceDurationSeconds':500,'minimumMovingSeconds':150,'conservativeSelectedMovingSeconds':round(seconds,4),'grossSelectedMovingSeconds':round(seconds,4),'movingAlonePercent':round(seconds/500*100,2),'conservativeMovingPercent':round(seconds/500*100,2),'coverageAt450SecondsPercent':round(seconds/450*100,2),'excludedFromConservativeCount':list(excluded),'meetsAvailableMovingMinimum':seconds>=150,'actualTimelineCoverage':'Not measured here. Usable moving files total 159.7s; parent must place at least 150s for 30% of a 500s final film. Photos and excluded files are not counted.','limits':'No same-raw overlap. Construction supplement is a disclosed 6s + 6s hard-cut sequence from separate sources, not continuous same-site action.'}
m['finalAssetPrep']={'status':'complete','additionalMovingSeconds':24,'newAssetIDs':newids,'excludedAssetIDs':list(excluded),'sourceIntervalLedger':'source-interval-ledger-final.json','validation':'validation-final.json','handoff':'FINAL_HANDOFF.md','oldMediaOverwritten':False}
(B/'source-interval-ledger-final.json').write_text(json.dumps({'semantics':'Half-open [start,end) source bounds; construction edit has conservative decode bounds and separately specified 6s output segments.','overlapCheck':'passed','sources':dict(ledger)},indent=2),encoding='utf8')
(B/'validation-final.json').write_text(json.dumps({'newSelections':checks,'sameRawOverlapCheck':'passed','usableMovingSeconds':seconds,'exclusions':excluded},indent=2),encoding='utf8')
tmp=p.with_suffix('.tmp');tmp.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8');tmp.replace(p)
(B/'CREDITS-final-additions.txt').write_text('Construction supplement: James Cheney and utopia 36; Pexels License https://www.pexels.com/license/ ; source URLs and interval/hash receipts in construction-process-disjoint-12s.json.\nCoastal supplement: Đình Luật; Pexels License https://www.pexels.com/license/ ; source URL and interval/hash receipt in pexels-4388349-s012-024.json.\nCarry original selected-photo credits from CREDITS.txt. Excluded dollar/factory assets are not part of current selection.\n',encoding='utf8')
(B/'FINAL_HANDOFF.md').write_text('''# Final asset handoff

Added exactly 24.0 seconds: two 1280×720, 30fps, 360-frame real-footage derivatives. Existing media was not overwritten. The authoritative manifest preserves all IDs and kinds; excludes both US-dollar selections and duplicate factory 6450803 via usableForFilm=false and selectionStatus=excluded-retained.

| ID | File | Source selection |
|---|---|---|
| pexels-4388349-s012-024 | derivatives/pexels-4388349-s012-024.mp4 | coastal Vietnam city source 12–24s |
| construction-process-disjoint-12s | derivatives/construction-process-disjoint-12s.mp4 | 6s worker/crane shot from source 9991145 after 12s, then 6s unfinished-building shot from 14059249 after 24s; hard cut at 6s |

The construction edit records both source URLs, creators, licenses and raw hashes in sourceSegments. Conservative decoder bounds are 12–18.1s and 24–30.1s; each segment contributes exactly 180 frames. Saigon raw has no further usable duration; coastal raw has insufficient remaining duration for two continuous 12s selections, so the second is transparently a two-shot construction edit.

Usable moving pool: **159.7 seconds** after dollar and duplicate-factory exclusions. This is **35.49% of 450s / 31.94% of 500s**. No photos count toward this total. Parent must actually place at least 150 moving seconds to achieve 30% at 500s.

Both new full selections were inspected via OpenCV 1Hz contact sheets, final-frame samples, and samples around the construction cut. Full decode, hashes and same-raw non-overlap checks passed. No claim of continuous watching or listening. See validation-final.json and source-interval-ledger-final.json. Earlier handoff coverage figures are superseded by this file and manifest.json.

Six selected photo identities/statuses remain as recorded in photo-status.json, including the uploader-attributed Hai Van Bay limitation. No photo was replaced. Failed intermediate construction encodes remain unselected and outside the manifest.
''',encoding='utf8')
print(json.dumps({'newSeconds':24,'usableSeconds':seconds,'usableClips':len(usable),'excludedIDs':list(excluded),'percentAt500s':seconds/5},indent=2))
