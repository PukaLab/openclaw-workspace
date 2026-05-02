from pathlib import Path
from pypdf import PdfReader
pmids = ['40284728','39410652','38667448','38206519','37702495','37042772','36980418','39892371']
base = Path('/data/.openclaw/workspace/subagents/scout/fulltext')
outdir = Path('/data/.openclaw/workspace/subagents/synthesizer/extractions/qiastat-dx-me-csf/text')
outdir.mkdir(parents=True, exist_ok=True)
for pmid in pmids:
    pdf = base / f'{pmid}.pdf'
    reader = PdfReader(str(pdf))
    texts=[]
    for i,p in enumerate(reader.pages, start=1):
        try:
            t = p.extract_text() or ''
        except Exception as e:
            t = f'[[EXTRACT_ERROR page {i}: {e}]]'
        texts.append(f'\n\n===== PAGE {i} =====\n'+t)
    (outdir / f'{pmid}.txt').write_text(''.join(texts))
    print(pmid, len(texts))
