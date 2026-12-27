#!/usr/bin/env python3
"""Fetch NSE IPO data from primary NSE endpoints.

Usage:
  python3 nse_ipo.py list
  python3 nse_ipo.py detail SYMBOL
  python3 nse_ipo.py announcements SYMBOL [count]
"""
import json
import sys
import time

import requests

BASE = "https://www.nseindia.com"
UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
)


def session():
    s = requests.Session()
    s.headers.update(
        {
            "User-Agent": UA,
            "Accept": "application/json, text/plain, */*",
            "Accept-Language": "en-US,en;q=0.9",
            "Referer": "https://www.nseindia.com/",
        }
    )
    s.get(BASE, timeout=20)
    return s


def get_json(s, path):
    r = s.get(BASE + path, timeout=30)
    r.raise_for_status()
    return r.json()


def cmd_list(s):
    data = get_json(s, "/api/all-upcoming-issues?category=ipo")
    if not data:
        print("No open or upcoming IPOs on NSE right now.")
        return
    for x in data:
        print(
            f"{x.get('companyName')} ({x.get('symbol')}) | {x.get('series')} | "
            f"{x.get('status')} | {x.get('issueStartDate')} to {x.get('issueEndDate')} | "
            f"{x.get('issuePrice')} | {x.get('issueType')}"
        )


def cmd_detail(s, symbol):
    data = get_json(s, f"/api/ipo-detail?symbol={symbol}")
    print("company:", data.get("companyName"))
    print("symbol:", symbol)
    print("as of:", time.strftime("%Y-%m-%d %H:%M:%S IST"))
    issue = data.get("issueInfo") or {}
    if issue.get("dataList"):
        print("\nissue info:")
        for row in issue["dataList"]:
            print("  ", row)
    print("\nbid details:")
    for row in data.get("bidDetails") or []:
        print("  ", row)
    active = (data.get("activeCat") or {}).get("dataList") or []
    if active:
        print("\ncategory breakdown:")
        for row in active:
            print("  ", row)


def cmd_announcements(s, symbol, count=20):
    data = get_json(
        s, f"/api/corporate-announcements?index=equities&symbol={symbol}"
    )
    for x in data[:count]:
        print(
            f"{x.get('an_dt')} | {x.get('desc')} | "
            f"{(x.get('attchmntText') or '')[:100]} | {x.get('attchmntFile')}"
        )


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    s = session()
    cmd = sys.argv[1]
    if cmd == "list":
        cmd_list(s)
    elif cmd == "detail":
        if len(sys.argv) < 3:
            sys.exit("symbol required")
        cmd_detail(s, sys.argv[2].upper())
    elif cmd == "announcements":
        if len(sys.argv) < 3:
            sys.exit("symbol required")
        n = int(sys.argv[3]) if len(sys.argv) > 3 else 20
        cmd_announcements(s, sys.argv[2].upper(), n)
    else:
        print(__doc__)
        sys.exit(1)


if __name__ == "__main__":
    main()
