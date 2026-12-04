import json,hashlib,subprocess
from pathlib import Path
from collections import defaultdict
import imageio_ffmpeg
BASE=Path(__file__).resolve().parent
path=BASE/'manifest.json';m=json.loads(path.read_text(encoding='utf8'))
newids=['pexels-7735858-s012-024','pexels-8731467-s012-024','pexels-14059249-s012-024','pexels-4388349','pexels-3450024']
observations={
'pexels-7735858-s012-024':'Hand adds and sorts US-dollar notes at source 16–23s; same table as earlier selection, disjoint source time. Not VND.',
'pexels-8731467-s012-024':'Two men continue reviewing a spiral-bound report; later framing reveals hands, page gestures and notebook more clearly. Text not readable.',
'pexels-14059249-s012-024':'Camera continues moving past unfinished concrete apartment towers; perspective changes across full interval and crane structure remains visible.',
'pexels-4388349':'Drone approaches coastal beachfront high-rises, surf and rows of beach umbrellas; buildings enlarge across selected interval. Pexels identifies Vietnam; exact coastal city not independently established.',
'pexels-3450024':'Real timelapse over river, moving clouds and boats at twilight, with distinctive stepped tower resembling Landmark 81 and surrounding apartment cluster. Pexels identifies Saigon; no current-project or funding inference.',
}
existing={a['id'] for a in m['assets']}
for ident in newids:
 f=BASE/f'{ident}.json';a=json.loads(f.read_text(encoding='utf8'))
 old=BASE/a['rawPath'];new=BASE/'raw'/old.name
 if old!=new and old.exists():
  assert not new.exists();old.rename(new)
 a['rawPath']=new.relative_to(BASE).as_posix();a['actualSubject']=observations[ident]
 a['inspection'].update(reviewed=True,observations=observations[ident]+' All timestamped samples spanning the selected interval were visually inspected; no visible added watermark. This is not continuous watching/listening.')
 if ident in ['pexels-4388349','pexels-3450024']:
  a['sourceReportedLocation']='Vietnam; coastal city unspecified' if ident.endswith('4388349') else 'Saigon / Ho Chi Minh City, Vietnam'
  a['location']={'value':a['sourceReportedLocation'],'basis':'Official Pexels page description, consistent with inspected imagery; exact camera location not independently geolocated.','independentlyVerified':False}
  a['limits'][0]='Illustrative location footage; does not establish Vingroup operations, funding or current conditions. Any exact property identity requires separate attribution.'
 f.write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8')
 if ident not in existing:m['assets'].append(a)
 else:m['assets']=[a if x['id']==ident else x for x in m['assets']]
videos=[a for a in m['assets'] if a['kind']=='video'];photos=[a for a in m['assets'] if a['kind']=='photograph']
photoReports=[]
for a in photos:
 a['selectionStatus']='selected'
 a['identityReview']={'status':'source-identification-consistent-with-pixels','basis':'Official Commons per-file title/description and actual decoded labeled photo contact-sheet review; not independent geolocation.','selectedFileConfirmed':True,'licenseMetadataConfirmed':True,'rawAndDerivativeHashesConfirmed':True}
 if a['id']=='vinhomes-hai-van':
  a['identityReview']['status']='source-attributed-project; visual-project-identity-unverified'
  a['identityReview']['limitation']='Photo shows coastal earthworks without identifiable project signage. Hai Van Bay attribution comes from Commons uploader metadata, not independently proven by pixels.'
 photoReports.append({'id':a['id'],'status':a['selectionStatus'],'actualSubject':a['actualSubject'],'rawPath':a['rawPath'],'derivativePath':a['derivativePath'],'license':a['license'],'creator':a['creator'],'identityReview':a['identityReview']})
 (BASE/f"{a['id']}.json").write_text(json.dumps(a,ensure_ascii=False,indent=2),encoding='utf8')
ledger=defaultdict(list);checks=[]
for a in m['assets']:
 for field,key in [('rawPath','raw'),('derivativePath','derivative')]:
  assert hashlib.sha256((BASE/a[field]).read_bytes()).hexdigest()==a['hash'][key],a['id']
 if a['kind']=='video':
  interval=a['selectedInterval'];ledger[a['rawPath']].append({'id':a['id'],**interval})
  if a['id'] in newids:
   r=subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-i',str(BASE/a['derivativePath']),'-f','null','-'],capture_output=True,text=True);assert r.returncode==0 and not r.stderr.strip(),r.stderr
  checks.append({'id':a['id'],'hashes':'passed','fullDerivativeDecode':'passed this expansion' if a['id'] in newids else 'passed prior preparation; unchanged hash'})
 else:checks.append({'id':a['id'],'hashes':'passed','identityReview':a['identityReview']['status']})
for raw,intervals in ledger.items():
 intervals.sort(key=lambda v:v['sourceStartSeconds'])
 for left,right in zip(intervals,intervals[1:]):assert left['sourceEndSeconds']<=right['sourceStartSeconds'],f'overlap {raw}'
gross=sum(a['selectedInterval']['derivativeDurationSeconds'] for a in videos)
exclude=['pexels-6450803'];conservative=gross-sum(a['selectedInterval']['derivativeDurationSeconds'] for a in videos if a['id'] in exclude)
added=sum(a['selectedInterval']['derivativeDurationSeconds'] for a in videos if a['id'] in newids)
m['counts']['movingClips']=len(videos);m['counts']['selectedPhotographs']=len(photos);m['selectedMovingSeconds']=round(gross,4)
m['coveragePlanning']={'filmReferenceDurationSeconds':450,'minimumMovingSeconds':135,'grossSelectedMovingSeconds':round(gross,4),'conservativeSelectedMovingSeconds':round(conservative,4),'conservativeMovingPercent':round(conservative/450*100,2),'movingAlonePercent':round(gross/450*100,2),'excludedFromConservativeCount':exclude,'exclusionReason':'Factory asset 6450803 depicts substantially the same setup as 4468754; no new factory footage was added.','meetsAvailableMovingMinimum':conservative>=135,'illustrativePlan':'Use 150–159.7s from the conservative pool for 33.3–35.5% moving coverage of approximately 450s, without counting photographs. Parent controls placement.','actualTimelineCoverage':'Not measured; prepared intervals are available files, not a claim that parent has already placed them.','limits':'Reused raws use strictly disjoint [start,end) intervals. Different time intervals can still depict the same subject/location. No repetition or synthetic extension was added.'}
m['expansion']={'additionalMovingSeconds':round(added,4),'newAssetIDs':newids,'newSourceCount':2,'disjointExistingSourceCount':3,'photoIdentityStatusFile':'photo-status.json','sourceIntervalLedger':'source-interval-ledger.json','originalIDsAndKindsPreserved':True}
assert len(existing & {a['id'] for a in m['assets']})==len(existing)
(BASE/'source-interval-ledger.json').write_text(json.dumps({'intervalSemantics':'Half-open [start,end) source seconds; adjacency is allowed; no same-raw overlaps.','sameRawOverlapCheck':'passed','crossSourceFactoryAlternativeExcluded':exclude,'sources':dict(ledger)},ensure_ascii=False,indent=2),encoding='utf8')
(BASE/'photo-status.json').write_text(json.dumps({'selectedPhotos':photoReports,'count':len(photos),'summary':'All six selected file pairs present, hashes match, Commons per-file licenses recorded and actual pixels inspected. Hai Van project identity remains uploader-attributed.'},ensure_ascii=False,indent=2),encoding='utf8')
(BASE/'validation-expansion.json').write_text(json.dumps({'checks':checks,'sameRawOverlapCheck':'passed','counts':m['counts'],'coverage':m['coveragePlanning']},ensure_ascii=False,indent=2),encoding='utf8')
tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8');tmp.replace(path)
credits='\n\n'.join(a.get('attributionText',f"{a['id']} — {a['creator']}; {a['license']} ({a['licenseURL']}); {a['sourceURL']}") for a in m['assets'])
(BASE/'CREDITS.txt').write_text(credits,encoding='utf8')
for ident in ['4388349','3450024']:
 receipt=BASE/f'research/asset-receipts/pexels-{ident}.json';d=json.loads(receipt.read_text(encoding='utf8'));d['file']=f'raw/pexels-{ident}.mp4';d['sourceRole']='Illustrative Vietnam city footage; does not establish current conditions, group operations or funding.';receipt.write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'additionalMovingSeconds':added,'grossSeconds':gross,'conservativeSeconds':conservative,'conservative450sPercent':conservative/450*100,'counts':m['counts']},indent=2))
