#!/usr/bin/env python3
import hashlib
import io
import json
import os
import tarfile
import time
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Dict, List, Tuple

import requests

ROOT = Path('/data/.openclaw/workspace/subagents/scout')
SEARCH_A = ROOT / 'searches' / '2026-04-19_qiastat-dx-me-csf.json'
SEARCH_B = ROOT / 'searches' / '2026-04-20_multiplex-pcr-me-csf-platform-agnostic.json'
TAGS_B = ROOT / 'searches' / '2026-04-20_multiplex-pcr-me-csf-platform-agnostic.tags.json'
FULLTEXT_DIR = ROOT / 'fulltext'
PENDING_MD = FULLTEXT_DIR / 'pending_manual.md'

ZOTERO_USER_ID = os.environ['ZOTERO_USER_ID']
ZOTERO_API_KEY = os.environ['ZOTERO_API_KEY']
BASE = f'https://api.zotero.org/users/{ZOTERO_USER_ID}'
HEADERS = {
    'Zotero-API-Version': '3',
    'Zotero-API-Key': ZOTERO_API_KEY,
}
TOP_NAME = 'QIAstat-Dx ME CSF performance'
SUBS = {
    'Core_QIAstat-Dx_direct': None,
    'Comparator_FilmArray': None,
    'Head_to_head': None,
    'Reviews_and_meta': None,
    'Other_panels_reference': None,
}
HIGH_OTHER = {
    '41153301','39858879','38246212','35360781','31863863','29902492',
    '29237781','29207725','27235088','26861363','26711555'
}
PMCID_OVERRIDES = {
    '36980418': 'PMC10047878',
    '38667448': 'PMC11048994',
    '37042772': 'PMC10269741',
    '37702495': 'PMC10595057',
    '41716049': 'PMC12921418',
    '40284728': 'PMC12029859',
    '39410652': 'PMC11475188',
}


def zot(method: str, path: str, **kwargs):
    headers = dict(HEADERS)
    headers.update(kwargs.pop('headers', {}))
    r = requests.request(method, BASE + path, headers=headers, timeout=60, **kwargs)
    r.raise_for_status()
    return r


def load_json(path: Path):
    return json.loads(path.read_text())


def ensure_collection(name: str, parent: str | None = None) -> str:
    path = '/collections' if parent is None else f'/collections/{parent}/collections'
    params = {'top': 1} if parent is None else None
    r = zot('GET', path, params=params)
    for c in r.json():
        if c['data']['name'] == name:
            return c['key']
    payload = [{'name': name}]
    if parent:
        payload[0]['parentCollection'] = parent
    zot('POST', '/collections', data=json.dumps(payload), headers={'Content-Type': 'application/json'})
    r = zot('GET', path, params=params)
    for c in r.json():
        if c['data']['name'] == name:
            return c['key']
    raise RuntimeError(f'Collection not found after creation: {name}')


def creators(authors: List[str]):
    out = []
    for author in authors:
        parts = author.split(' ', 1)
        if len(parts) == 2:
            last, first = parts[0], parts[1]
        else:
            last, first = author, ''
        out.append({'creatorType': 'author', 'lastName': last, 'firstName': first})
    return out


def item_payload(p: dict, collection_keys: List[str], tags: List[str], origins: List[str]):
    extra = [f"PMID: {p['pmid']}", f"Search origin: {', '.join(sorted(origins))}"]
    return {
        'itemType': 'journalArticle',
        'title': p['title'],
        'creators': creators(p.get('authors', [])),
        'abstractNote': (p.get('abstract', {}) or {}).get('full_text', ''),
        'publicationTitle': p.get('journal', ''),
        'date': str(p.get('publication_date') or p.get('year') or ''),
        'DOI': p.get('doi') or '',
        'url': f"https://doi.org/{p['doi']}" if p.get('doi') else f"https://pubmed.ncbi.nlm.nih.gov/{p['pmid']}/",
        'extra': '\n'.join(extra),
        'collections': collection_keys,
        'tags': [{'tag': t} for t in tags],
    }


def extract_pmid(item: dict) -> str | None:
    extra = item['data'].get('extra', '') or ''
    for line in extra.splitlines():
        if line.startswith('PMID:'):
            return line.split(':', 1)[1].strip()
    return None


def fetch_top_items(collection_key: str) -> Dict[str, dict]:
    items = {}
    start = 0
    while True:
        r = zot('GET', f'/collections/{collection_key}/items/top', params={'limit': 100, 'start': start})
        batch = r.json()
        if not batch:
            break
        for item in batch:
            pmid = extract_pmid(item)
            if pmid:
                items[pmid] = item
        start += len(batch)
    return items


def create_items(payloads: List[dict]):
    if not payloads:
        return
    batch_size = 10
    for i in range(0, len(payloads), batch_size):
        batch = payloads[i:i + batch_size]
        zot('POST', '/items', data=json.dumps(batch), headers={'Content-Type': 'application/json'})


def md5_file(path: Path):
    h = hashlib.md5()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def create_attachment(parent_key: str, filename: str) -> tuple[str, int]:
    payload = [{
        'itemType': 'attachment',
        'parentItem': parent_key,
        'linkMode': 'imported_file',
        'title': filename,
        'filename': filename,
        'contentType': 'application/pdf',
        'tags': [{'tag': 'OA_PDF'}],
    }]
    zot('POST', '/items', data=json.dumps(payload), headers={'Content-Type': 'application/json'})
    r = zot('GET', f'/items/{parent_key}/children')
    for item in r.json():
        if item['data'].get('filename') == filename:
            return item['key'], item.get('version', 0)
    raise RuntimeError(f'Attachment not found for {parent_key}')


def upload_attachment(attachment_key: str, attachment_version: int, path: Path):
    params = {
        'md5': md5_file(path),
        'filename': path.name,
        'filesize': str(path.stat().st_size),
        'mtime': str(int(path.stat().st_mtime * 1000)),
    }
    r = zot('POST', f'/items/{attachment_key}/file', data=params, headers={'If-None-Match': '*'})
    if r.status_code == 204:
        return
    info = r.json()
    if info.get('exists'):
        return
    upload_url = info['url']
    body = info['prefix'].encode() + path.read_bytes() + info['suffix'].encode()
    up = requests.post(upload_url, data=body, headers={'Content-Type': info['contentType']}, timeout=120)
    up.raise_for_status()
    zot('POST', f"/items/{attachment_key}/file", data={'upload': info['uploadKey']}, headers={'If-None-Match': '*'})


def find_existing_attachment(parent_key: str, filename: str) -> dict | None:
    r = zot('GET', f'/items/{parent_key}/children')
    for item in r.json():
        if item['data'].get('filename') == filename:
            return item
    return None


def get_unpaywall(doi: str):
    r = requests.get(f'https://api.unpaywall.org/v2/{doi}', params={'email': 'puka@jcmedlab.com'}, timeout=60)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    return r.json()


def download_pdf(url: str, dest: Path) -> bool:
    with requests.get(url, stream=True, timeout=120, allow_redirects=True) as r:
        r.raise_for_status()
        ctype = r.headers.get('Content-Type', '').lower()
        if 'pdf' not in ctype and not url.lower().endswith('.pdf'):
            head = next(r.iter_content(8), b'')
            if not head.startswith(b'%PDF-'):
                return False
            dest.write_bytes(head + b''.join(r.iter_content(1024 * 1024)))
            return True
        with dest.open('wb') as f:
            for chunk in r.iter_content(1024 * 1024):
                if chunk:
                    f.write(chunk)
    return True


def fetch_pmc_pdf(pmcid: str, dest: Path) -> bool:
    for url in [
        f'https://europepmc.org/articles/{pmcid}?pdf=render',
        f'https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/pdf/',
    ]:
        try:
            if download_pdf(url, dest):
                return True
        except Exception:
            pass
    oa = requests.get(f'https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}', timeout=60)
    oa.raise_for_status()
    root = ET.fromstring(oa.text)
    link = root.find('.//link[@format="tgz"]')
    if link is None:
        return False
    href = link.attrib['href']
    r = requests.get(href, timeout=120)
    r.raise_for_status()
    with tarfile.open(fileobj=io.BytesIO(r.content), mode='r:gz') as tf:
        pdf_members = [m for m in tf.getmembers() if m.name.lower().endswith('.pdf')]
        if not pdf_members:
            return False
        member = pdf_members[0]
        extracted = tf.extractfile(member)
        if extracted is None:
            return False
        dest.write_bytes(extracted.read())
    return True


def main():
    a = load_json(SEARCH_A)
    b = load_json(SEARCH_B)
    tags = load_json(TAGS_B)
    by_b = {p['pmid']: p for p in b['papers']}

    items: Dict[str, dict] = {}

    # Search A: all 10 into core
    for p in a['papers']:
        items[p['pmid']] = {
            'paper': p,
            'collections': {'Core_QIAstat-Dx_direct'},
            'tags': {'scout_v0.2', 'origin_A', 'search_A_qiastat'},
            'origins': {'A'},
        }

    # Search B selected sets
    for p in b['papers']:
        pmid = p['pmid']
        tag = tags.get(pmid)
        include = False
        collections = set()
        if tag == 'QIA_ME_direct':
            include = True
            collections.add('Core_QIAstat-Dx_direct')
        elif tag == 'FA_ME_direct':
            include = True
            collections.add('Comparator_FilmArray')
        elif tag == 'head_to_head':
            include = True
            collections.add('Head_to_head')
        elif tag == 'review':
            include = True
            collections.add('Reviews_and_meta')
        elif tag == 'other_panel_direct' and pmid in HIGH_OTHER:
            include = True
            collections.add('Other_panels_reference')
        if not include:
            continue
        if pmid not in items:
            items[pmid] = {
                'paper': p,
                'collections': set(),
                'tags': {'scout_v0.2'},
                'origins': set(),
            }
        items[pmid]['collections'].update(collections)
        items[pmid]['tags'].update({tag, 'origin_B', 'search_B_platform_agnostic'})
        items[pmid]['origins'].add('B')

    top_key = ensure_collection(TOP_NAME)
    subkeys = {name: ensure_collection(name, top_key) for name in SUBS}
    top_url = f'https://www.zotero.org/users/{ZOTERO_USER_ID}/collections/{top_key}'

    existing = fetch_top_items(top_key)
    payloads = []
    for pmid, meta in items.items():
        if pmid in existing:
            continue
        payloads.append(item_payload(
            meta['paper'],
            [top_key] + [subkeys[name] for name in sorted(meta['collections'])],
            sorted(meta['tags']),
            sorted(meta['origins']),
        ))
    create_items(payloads)
    time.sleep(1)
    existing = fetch_top_items(top_key)

    FULLTEXT_DIR.mkdir(parents=True, exist_ok=True)
    oa_downloaded = []
    pending = []
    for p in a['papers']:
        pmid = p['pmid']
        doi = p.get('doi') or ''
        item = existing.get(pmid)
        if not item:
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://pubmed.ncbi.nlm.nih.gov/{pmid}/', 'missing_zotero_item'))
            continue
        if not doi:
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://pubmed.ncbi.nlm.nih.gov/{pmid}/', 'no_doi'))
            continue
        dest = FULLTEXT_DIR / f'{pmid}.pdf'
        pmcid = PMCID_OVERRIDES.get(pmid)
        if pmcid:
            try:
                ok = fetch_pmc_pdf(pmcid, dest)
                if not ok:
                    if dest.exists():
                        dest.unlink()
                else:
                    parent_key = item['key']
                    existing_attachment = find_existing_attachment(parent_key, dest.name)
                    if existing_attachment:
                        if not existing_attachment['data'].get('md5'):
                            upload_attachment(existing_attachment['key'], existing_attachment.get('version', 0), dest)
                    else:
                        att_key, att_version = create_attachment(parent_key, dest.name)
                        upload_attachment(att_key, att_version, dest)
                    oa_downloaded.append((pmid, doi))
                    continue
            except Exception:
                if dest.exists():
                    dest.unlink()
        try:
            upw = get_unpaywall(doi)
        except Exception:
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://doi.org/{doi}', 'unpaywall_error'))
            continue
        if not upw or not upw.get('is_oa'):
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://doi.org/{doi}', 'closed_access'))
            continue
        loc = upw.get('best_oa_location') or {}
        pdf_url = loc.get('url_for_pdf') or loc.get('url')
        if not pdf_url:
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://doi.org/{doi}', 'oa_no_pdf_url'))
            continue
        try:
            ok = download_pdf(pdf_url, dest)
            if not ok:
                pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://doi.org/{doi}', 'pdf_download_failed'))
                if dest.exists():
                    dest.unlink()
                continue
        except Exception:
            pending.append((pmid, doi, p.get('journal',''), p['title'], f'https://doi.org/{doi}', 'pdf_download_error'))
            if dest.exists():
                dest.unlink()
            continue
        parent_key = item['key']
        existing_attachment = find_existing_attachment(parent_key, dest.name)
        if existing_attachment:
            if not existing_attachment['data'].get('md5'):
                upload_attachment(existing_attachment['key'], existing_attachment.get('version', 0), dest)
        else:
            att_key, att_version = create_attachment(parent_key, dest.name)
            upload_attachment(att_key, att_version, dest)
        oa_downloaded.append((pmid, doi))

    with PENDING_MD.open('w') as f:
        f.write('# Pending manual full-text retrieval\n\n')
        f.write('- Fecha: 2026-04-20\n')
        f.write('- Scope: Core_QIAstat-Dx_direct (búsqueda A)\n\n')
        for pmid, doi, journal, title, url, reason in pending:
            f.write(f'- PMID: {pmid}\n')
            f.write(f'  - DOI: {doi or "N/A"}\n')
            f.write(f'  - Journal: {journal}\n')
            f.write(f'  - Título: {title}\n')
            f.write(f'  - URL: {url}\n')
            f.write(f'  - Motivo: {reason}\n')

    result = {
        'top_url': top_url,
        'top_key': top_key,
        'imported_total_unique': len(items),
        'oa_downloaded': oa_downloaded,
        'pending_manual': pending,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
