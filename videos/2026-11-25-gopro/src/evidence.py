from pathlib import Path
import hashlib, json, requests, fitz

B = Path(__file__).resolve().parents[1]
D = B/'evidence'
D.mkdir(parents=True, exist_ok=True)
DOCS = {
    'ar15': 'https://s21.q4cdn.com/291350743/files/doc_financials/2015/GoPro_-_2015_Annual_Report.pdf',
    'ar16': 'https://s21.q4cdn.com/291350743/files/doc_financials/CLEAN-GoPro-Form-10-K-FINAL.pdf',
    'ar25': 'https://s21.q4cdn.com/291350743/files/doc_financials/2026/ar/Annual-Report-to-Security-Holders.pdf',
}

def fetch():
    for key,url in DOCS.items():
        path=D/(key+'.pdf')
        if not path.exists():
            r=requests.get(url,timeout=50,headers={'User-Agent':'Mozilla/5.0'}); r.raise_for_status()
            assert r.content.startswith(b'%PDF'); path.write_bytes(r.content)
        with fitz.open(path) as doc:
            for i, p in enumerate(doc):
                s=p.get_text(); terms=['1,619,971','651,','2.36 million','2015 Fourth','97.','1,185,481','105,','652 million','51,','subscription and service']
                hits=[term for term in terms if term.lower() in s.lower()];
                if len(hits)>1: print(key,i+1,hits)
    (D/'sources.json').write_text(json.dumps([{ 'file':k+'.pdf','url':v,'sha256':hashlib.sha256((D/(k+'.pdf')).read_bytes()).hexdigest()} for k,v in DOCS.items()],indent=2),'utf8')

if __name__=='__main__': fetch()
