#!/usr/bin/env python3
"""Compares each pricing page's dollar figures with the ones src/catalog.json
last saw there, and prints what moved.

`figures` is every amount on the page, whatever it prices. `planFigures` is
the amounts that follow each plan's name, so a plan moving to an amount the
page already shows elsewhere still counts. A plan name with no amount after it
any more counts as moved too: the page was read, and its plans changed.

A page whose HTML carries no prices (`rendered: client`) cannot be checked
this way and is listed as such. A page that refuses the fetch is reported as
unread, never as changed. Exits 1 when a figure moved, 0 otherwise.
"""

import html
import itertools
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "src" / "catalog.json"
USER_AGENT = "inferfolio-catalog-canary (+https://github.com/Arzaroth/inferfolio)"
# A plan's price is among this many text nodes after its name. Further off, the
# name is only a mention.
PRICE_WITHIN = 5


def text_nodes(page):
    page = re.sub(r"(?s)<(script|style)[^>]*>.*?</\1>", " ", page)
    page = re.sub(r"\$\s*(?:<[^>]+>\s*)+(?=\d)", "$", page)
    nodes = (" ".join(html.unescape(n).split()) for n in re.split(r"<[^>]+>", page))
    return [n for n in nodes if n]


def figures(nodes):
    found = re.findall(r"\$\s?(\d+(?:,\d{3})*(?:\.\d+)?)", " ".join(nodes))
    return [float(f.replace(",", "")) for f in found]


def plan_figures(nodes, expected):
    """For each plan, the distinct runs of amounts that follow its name, up to
    the next plan's name. A run is as long as the one `expected` records, or
    longer when more amounts sit by the name, as a discount beside a struck-out
    price does."""
    seen = {plan: [] for plan in expected}
    for i, plan in enumerate(nodes):
        if plan not in expected:
            continue
        card = list(itertools.takewhile(lambda n: n not in expected, nodes[i + 1 :]))
        beside = len(figures(card[:PRICE_WITHIN]))
        if not beside:
            continue
        amounts = figures(card)[: max(beside, len(expected[plan]))]
        if amounts not in seen[plan]:
            seen[plan].append(amounts)
    return seen


def show(amounts):
    return ", ".join(f"${x:g}" for x in amounts) or "none"


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", "replace")


def check(provider, pricing, read=fetch):
    url = pricing["url"]
    if pricing["rendered"] != "server":
        return ("unchecked", f"{provider}: {url} fills its prices in with a script")
    try:
        nodes = text_nodes(read(url))
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return ("unread", f"{provider}: {url} could not be read ({e})")
    seen = set(figures(nodes))
    expected = set(float(f) for f in pricing.get("figures", []))
    if not seen:
        return ("unread", f"{provider}: {url} showed no dollar figure at all")
    moved = []
    plans = pricing.get("planFigures", {})
    for plan, found in plan_figures(nodes, plans).items():
        if not found:
            moved.append(f"no price after {plan}, was {show(plans[plan])}")
        for amounts in found:
            if amounts != plans[plan]:
                moved.append(f"{plan} at {show(amounts)}, was {show(plans[plan])}")
    added, gone = sorted(seen - expected), sorted(expected - seen)
    if added or gone:
        moved.append(f"{show(added)} new, {show(gone)} gone")
    if not moved:
        return ("same", f"{provider}: {url} unchanged")
    return ("changed", f"{provider}: {url} now shows {'; '.join(moved)}")


def main():
    catalog = json.loads(CATALOG.read_text())
    results = [check(name, p["pricing"]) for name, p in catalog["providers"].items()]
    for kind in ("changed", "unread", "unchecked", "same"):
        for k, line in results:
            if k == kind:
                print(f"{kind}: {line}")
    return 1 if any(k == "changed" for k, _ in results) else 0


if __name__ == "__main__":
    sys.exit(main())
