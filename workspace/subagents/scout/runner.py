#!/usr/bin/env python3
import json
import sys
import time
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
import xml.etree.ElementTree as ET

import requests

SCOUT_VERSION = "0.1.0"
ESEARCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH_URL = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
REQUEST_DELAY_SECONDS = 0.34
REQUEST_TIMEOUT_SECONDS = 20


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def error_payload(code: str, message: str, query: Optional[str] = None, search_datetime: Optional[str] = None, endpoint: Optional[str] = None) -> Dict[str, Any]:
    details: Dict[str, Any] = {}
    if query is not None:
        details["query_attempted"] = query
    if search_datetime is not None:
        details["search_datetime"] = search_datetime
    if endpoint is not None:
        details["endpoint"] = endpoint

    payload: Dict[str, Any] = {
        "status": "error",
        "scout_version": SCOUT_VERSION,
        "error": {
            "code": code,
            "message": message,
        },
    }
    if details:
        payload["error"]["details"] = details
    return payload


def load_input() -> Dict[str, Any]:
    if len(sys.argv) > 1 and sys.argv[1] not in {"-", "--stdin"}:
        with open(sys.argv[1], "r", encoding="utf-8") as f:
            return json.load(f)
    raw = sys.stdin.read().strip()
    if not raw:
        raise ValueError("No input JSON provided")
    return json.loads(raw)


def parse_search_datetime(value: str) -> datetime:
    dt = datetime.fromisoformat(value)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def compute_upper_date(search_dt: datetime) -> datetime.date:
    now_utc = datetime.now(timezone.utc)
    effective = search_dt.astimezone(timezone.utc)
    if effective > now_utc:
        effective = now_utc
    return effective.date()


def validate_input(payload: Dict[str, Any]) -> Dict[str, Any]:
    question = payload.get("question")
    query = payload.get("query")
    years_back = payload.get("years_back", 7)
    cap = payload.get("cap", 50)
    search_datetime = payload.get("search_datetime")

    if not isinstance(question, str) or not question.strip():
        raise ValueError("question must be a non-empty string")
    if not isinstance(query, str) or not query.strip():
        raise ValueError("query must be a non-empty string")
    if not isinstance(years_back, int) or years_back < 0:
        raise ValueError("years_back must be an integer >= 0")
    if not isinstance(cap, int) or cap < 1:
        raise ValueError("cap must be an integer >= 1")
    if not isinstance(search_datetime, str) or not search_datetime.strip():
        raise ValueError("search_datetime must be a non-empty ISO 8601 string")

    parsed_dt = parse_search_datetime(search_datetime)
    upper_date = compute_upper_date(parsed_dt)
    lower_year = upper_date.year - years_back
    lower_date = f"{lower_year:04d}/01/01"
    upper_date_str = upper_date.strftime("%Y/%m/%d")

    return {
        "question": question.strip(),
        "query": query,
        "years_back": years_back,
        "cap": cap,
        "search_datetime": search_datetime,
        "search_datetime_parsed": parsed_dt,
        "lower_date": lower_date,
        "upper_date": upper_date_str,
    }


def sleep_for_rate_limit() -> None:
    time.sleep(REQUEST_DELAY_SECONDS)


def pubmed_get(url: str, params: Dict[str, Any]) -> requests.Response:
    try:
        response = requests.get(url, params=params, timeout=REQUEST_TIMEOUT_SECONDS)
        response.raise_for_status()
        return response
    except requests.Timeout as exc:
        raise RuntimeError(json.dumps({"code": "PUBMED_TIMEOUT", "message": "PubMed E-utilities did not respond within the configured timeout.", "endpoint": url})) from exc
    except requests.RequestException as exc:
        raise RuntimeError(json.dumps({"code": "PUBMED_UNAVAILABLE", "message": f"PubMed E-utilities request failed: {exc}", "endpoint": url})) from exc


def esearch(query: str, cap: int) -> Dict[str, Any]:
    params = {
        "db": "pubmed",
        "term": query,
        "retmode": "xml",
        "retmax": cap,
        "usehistory": "n",
    }
    response = pubmed_get(ESEARCH_URL, params)
    root = ET.fromstring(response.text)
    count_text = root.findtext("Count", default="0")
    total_available = int(count_text)
    id_list = [node.text for node in root.findall("./IdList/Id") if node.text]
    return {
        "total_available": total_available,
        "pmids": id_list,
    }


def normalize_publication_date(pub_date_node: Optional[ET.Element], article_date_nodes: List[ET.Element], year_fallback: Optional[int]) -> str:
    for article_date in article_date_nodes:
        year = article_date.findtext("Year")
        month = article_date.findtext("Month")
        day = article_date.findtext("Day")
        normalized = normalize_date_parts(year, month, day)
        if normalized:
            return normalized

    if pub_date_node is not None:
        year = pub_date_node.findtext("Year")
        month = pub_date_node.findtext("Month")
        day = pub_date_node.findtext("Day")
        medline_date = pub_date_node.findtext("MedlineDate")
        normalized = normalize_date_parts(year, month, day)
        if normalized:
            return normalized
        if medline_date:
            normalized = normalize_medline_date(medline_date)
            if normalized:
                return normalized

    if year_fallback is not None:
        return f"{year_fallback:04d}-01-01"
    return ""


def normalize_date_parts(year: Optional[str], month: Optional[str], day: Optional[str]) -> Optional[str]:
    if not year:
        return None
    y = safe_int(year)
    if y is None:
        return None
    m = parse_month(month) if month else 1
    d = safe_int(day) if day else 1
    if m is None:
        m = 1
    if d is None:
        d = 1
    m = max(1, min(m, 12))
    d = max(1, min(d, 31))
    return f"{y:04d}-{m:02d}-{d:02d}"


def normalize_medline_date(value: str) -> Optional[str]:
    stripped = value.strip()
    if not stripped:
        return None
    year_digits = "".join(ch for ch in stripped[:4] if ch.isdigit())
    if len(year_digits) == 4:
        return f"{int(year_digits):04d}-01-01"
    for token in stripped.replace("-", " ").replace("/", " ").split():
        if token.isdigit() and len(token) == 4:
            return f"{int(token):04d}-01-01"
    return None


def parse_month(value: str) -> Optional[int]:
    if not value:
        return None
    value = value.strip()
    if value.isdigit():
        return int(value)
    lookup = {
        "jan": 1, "january": 1,
        "feb": 2, "february": 2,
        "mar": 3, "march": 3,
        "apr": 4, "april": 4,
        "may": 5,
        "jun": 6, "june": 6,
        "jul": 7, "july": 7,
        "aug": 8, "august": 8,
        "sep": 9, "sept": 9, "september": 9,
        "oct": 10, "october": 10,
        "nov": 11, "november": 11,
        "dec": 12, "december": 12,
    }
    return lookup.get(value.lower())


def safe_int(value: Optional[str]) -> Optional[int]:
    if value is None:
        return None
    value = value.strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        return None


def extract_authors(article_node: ET.Element) -> List[str]:
    authors: List[str] = []
    for author in article_node.findall("./AuthorList/Author"):
        collective = text_or_none(author.findtext("CollectiveName"))
        if collective:
            authors.append(collective)
            continue
        last_name = text_or_none(author.findtext("LastName"))
        fore_name = text_or_none(author.findtext("ForeName"))
        initials = text_or_none(author.findtext("Initials"))
        if last_name and fore_name:
            authors.append(f"{last_name} {fore_name}")
        elif last_name and initials:
            authors.append(f"{last_name} {initials}")
        elif last_name:
            authors.append(last_name)
    return authors


def text_or_none(value: Optional[str]) -> Optional[str]:
    if value is None:
        return None
    stripped = value.strip()
    return stripped or None


def extract_abstract(article_node: ET.Element) -> Dict[str, Any]:
    abstract_texts = article_node.findall("./Abstract/AbstractText")
    sections: List[Dict[str, str]] = []
    full_parts: List[str] = []

    for item in abstract_texts:
        text = "".join(item.itertext()).strip()
        if not text:
            continue
        label = item.attrib.get("Label") or item.attrib.get("NlmCategory") or ""
        if label:
            sections.append({"label": label, "text": text})
            full_parts.append(f"{label}: {text}")
        else:
            full_parts.append(text)

    return {
        "full_text": " ".join(full_parts).strip(),
        "sections": sections,
    }


def extract_publication_types(article_node: ET.Element) -> List[str]:
    values: List[str] = []
    for node in article_node.findall("./PublicationTypeList/PublicationType"):
        text = text_or_none("".join(node.itertext()))
        if text:
            values.append(text)
    return values


def extract_doi(pubmed_article: ET.Element) -> Optional[str]:
    for node in pubmed_article.findall(".//ArticleIdList/ArticleId"):
        if node.attrib.get("IdType") == "doi":
            text = text_or_none("".join(node.itertext()))
            if text:
                return text
    return None


def extract_year(article_node: ET.Element, journal_issue_pub_date: Optional[ET.Element], article_date_nodes: List[ET.Element]) -> Optional[int]:
    for article_date in article_date_nodes:
        year = safe_int(article_date.findtext("Year"))
        if year is not None:
            return year
    if journal_issue_pub_date is not None:
        year = safe_int(journal_issue_pub_date.findtext("Year"))
        if year is not None:
            return year
        medline = journal_issue_pub_date.findtext("MedlineDate")
        if medline:
            normalized = normalize_medline_date(medline)
            if normalized:
                return int(normalized[:4])
    return None


def parse_pubmed_article(pubmed_article: ET.Element) -> Dict[str, Any]:
    medline = pubmed_article.find("./MedlineCitation")
    article = medline.find("./Article") if medline is not None else None
    if medline is None or article is None:
        raise ValueError("Malformed PubMed article record")

    pmid = text_or_none(medline.findtext("./PMID")) or ""
    title = text_or_none("".join(article.find("./ArticleTitle").itertext()) if article.find("./ArticleTitle") is not None else "") or ""
    journal = text_or_none(article.findtext("./Journal/Title")) or ""
    article_date_nodes = article.findall("./ArticleDate")
    journal_issue_pub_date = article.find("./Journal/JournalIssue/PubDate")
    year = extract_year(article, journal_issue_pub_date, article_date_nodes)
    publication_date = normalize_publication_date(journal_issue_pub_date, article_date_nodes, year)
    abstract = extract_abstract(article)
    authors = extract_authors(article)
    publication_types = extract_publication_types(article)
    doi = extract_doi(pubmed_article)

    return {
        "pmid": pmid,
        "doi": doi,
        "title": title,
        "authors": authors,
        "year": year or 0,
        "journal": journal,
        "publication_date": publication_date,
        "abstract": abstract,
        "publication_types": publication_types,
    }


def efetch(pmids: List[str]) -> List[Dict[str, Any]]:
    if not pmids:
        return []
    params = {
        "db": "pubmed",
        "id": ",".join(pmids),
        "retmode": "xml",
    }
    response = pubmed_get(EFETCH_URL, params)
    root = ET.fromstring(response.text)
    papers: List[Dict[str, Any]] = []
    for pubmed_article in root.findall("./PubmedArticle"):
        try:
            papers.append(parse_pubmed_article(pubmed_article))
        except Exception:
            continue
    papers.sort(key=lambda p: (p.get("publication_date") or "", p.get("pmid") or ""), reverse=True)
    return papers


def build_zero_results_payload(validated: Dict[str, Any], total_available: int) -> Dict[str, Any]:
    return {
        "status": "ok",
        "scout_version": SCOUT_VERSION,
        "query_executed": validated["query"],
        "window_years": validated["years_back"],
        "search_datetime": validated["search_datetime"],
        "results_count": 0,
        "total_available": total_available,
        "papers": [],
        "suggestions": [
            "Add relevant free-text synonyms for the platform or disease concept.",
            "Replace an overly restrictive MeSH-only block with MeSH plus free-text terms.",
            "Remove a restrictive concept that may already be implied elsewhere in the query.",
            "Widen the time window beyond the current years_back setting.",
            "Add or broaden diagnostic terms such as diagnostic accuracy, sensitivity, or specificity.",
        ],
    }


def main() -> int:
    try:
        raw_input = load_input()
        validated = validate_input(raw_input)
    except Exception as exc:
        print(json.dumps(error_payload("INVALID_INPUT", str(exc)), ensure_ascii=False, indent=2))
        return 1

    try:
        search_result = esearch(validated["query"], validated["cap"])
        sleep_for_rate_limit()
        total_available = search_result["total_available"]
        pmids = search_result["pmids"]

        if total_available == 0 or not pmids:
            print(json.dumps(build_zero_results_payload(validated, total_available), ensure_ascii=False, indent=2))
            return 0

        papers = efetch(pmids)
        payload = {
            "status": "ok",
            "scout_version": SCOUT_VERSION,
            "query_executed": validated["query"],
            "window_years": validated["years_back"],
            "search_datetime": validated["search_datetime"],
            "results_count": len(papers),
            "total_available": total_available,
            "papers": papers[: validated["cap"]],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0
    except RuntimeError as exc:
        try:
            parsed = json.loads(str(exc))
            print(json.dumps(error_payload(parsed.get("code", "PUBMED_ERROR"), parsed.get("message", "PubMed request failed."), query=validated["query"], search_datetime=validated["search_datetime"], endpoint=parsed.get("endpoint")), ensure_ascii=False, indent=2))
            return 1
        except Exception:
            print(json.dumps(error_payload("PUBMED_ERROR", str(exc), query=validated["query"], search_datetime=validated["search_datetime"]), ensure_ascii=False, indent=2))
            return 1
    except Exception as exc:
        print(json.dumps(error_payload("RUNNER_ERROR", str(exc), query=validated["query"], search_datetime=validated["search_datetime"]), ensure_ascii=False, indent=2))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
