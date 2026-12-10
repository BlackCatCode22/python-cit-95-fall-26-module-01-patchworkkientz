"""Live web search for the researcher agent."""

import requests
from bs4 import BeautifulSoup

MAX_RESULTS = 4
PAGE_CHAR_LIMIT = 900
RESULT_CHAR_LIMIT = 3500
REQUEST_TIMEOUT = 8
USER_AGENT = "CIT95ResearchAssistant/1.0"


def search_web(query: str) -> str:
    """Search the live web and return short text snippets with source URLs."""
    query = (query or "").strip()
    if query == "":
        return "Search failed: the query was empty."

    try:
        results = _duckduckgo_text(query, MAX_RESULTS)
    except Exception as error:
        return "Search failed: " + str(error)

    if len(results) == 0:
        return "Search returned no results for: " + query

    blocks = []
    for index, result in enumerate(results, start=1):
        title = result.get("title") or "Untitled"
        url = result.get("href") or result.get("url") or ""
        snippet = result.get("body") or result.get("snippet") or ""
        page_text = _fetch_page_text(url) if url else ""
        block = f"[{index}] {title}\nURL: {url}\nSnippet: {snippet}"
        if page_text:
            block += "\nPage text: " + page_text
        blocks.append(block)

    report = "\n\n".join(blocks)
    if len(report) > RESULT_CHAR_LIMIT:
        report = report[:RESULT_CHAR_LIMIT] + "\n[truncated]"
    return report


def _duckduckgo_text(query, max_results):
    try:
        from duckduckgo_search import DDGS
    except ImportError:
        from ddgs import DDGS

    raw_results = DDGS().text(query, max_results=max_results)
    if isinstance(raw_results, list):
        return raw_results
    return list(raw_results)


def _fetch_page_text(url):
    """Pull visible text from a result page. Skip the page if it will not load."""
    try:
        response = requests.get(
            url,
            timeout=REQUEST_TIMEOUT,
            headers={"User-Agent": USER_AGENT},
        )
        response.raise_for_status()
    except requests.RequestException:
        return ""

    content_type = response.headers.get("Content-Type", "")
    if "html" not in content_type and "text" not in content_type:
        return ""

    soup = BeautifulSoup(response.text, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    text = " ".join(soup.get_text(" ", strip=True).split())
    return text[:PAGE_CHAR_LIMIT]
