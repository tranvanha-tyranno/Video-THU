from pathlib import Path
import hashlib,json,requests,fitz

B=Path(__file__).resolve().parents[1]
D=B/'research';D.mkdir(exist_ok=True)
base='https://d18rn0p25nwr6d.cloudfront.net/CIK-0001500435/'
urls={
 'fy25-amended':base+'a8569eca-8a60-45e3-bf83-893d3f3495e5.pdf',
 'q3-26':base+'6e21b460-883c-4b6f-80ee-c54f3fee9998.pdf',
 'proxy-nov23':base+'bd2bde3a-1a42-4a9d-bebb-ed6dbb7dedbd.pdf',
 'fy15':'https://investor.gopro.com/press-releases/press-release-details/2016/GoPro-Announces-Fourth-Quarter-and-Full-Year-2015-Results/default.aspx',
 'karma-recall':'https://s21.q4cdn.com/291350743/files/doc_news/GoPro-Announces-Karma-Recall-and-Refund-Program.pdf',
 'karma-repair':'https://investor.gopro.com/press-releases/press-release-details/2017/GoPros-Karma-Returns/default.aspx',
 'karma-exit':'https://investor.gopro.com/press-releases/press-release-details/2018/GoPro-Announces-Preliminary-Fourth-Quarter-2017-Results/default.aspx',
 'strategic-review':'https://s21.q4cdn.com/291350743/files/doc_news/GoPro-Board-of-Directors-Announces-Review-of-Strategic-Alternatives-2026.pdf',
 'market-observation':'https://www.financecharts.com/stocks/GPRO/summary/market-cap',
}
manifest=[]
for name,url in urls.items():
    ext='.pdf' if url.endswith('.pdf') else '.html'
    p=D/(name+ext)
    try:
        if not p.exists():
            r=requests.get(url,timeout=45);r.raise_for_status();p.write_bytes(r.content)
        doc={'key':name,'url':url,'path':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
        if name in ('fy25-amended','q3-26','proxy-nov23'):
            pdf=fitz.open(p)
            key={'fy25-amended':'106,275','q3-26':'operating cash outflows','proxy-nov23':'$1.14'}[name]
            found=[i+1 for i,page in enumerate(pdf) if key in page.get_text()]
            print(name,len(pdf),key,found[:12],flush=True)
            doc['physicalPagesWithKey']=found
        manifest.append(doc)
    except Exception as e:
        manifest.append({'key':name,'url':url,'error':str(e)})
(D/'manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False),'utf8')
