#!/usr/bin/env python3
"""Extract text from a PDF and search terms with page numbers.

Usage:
  python3 pdf_extract.py text file.pdf -o out.txt
  python3 pdf_extract.py search out.txt "term1" "term2"
"""
import argparse
import re
import sys

from pypdf import PdfReader


def extract(pdf_path, out_path):
    reader = PdfReader(pdf_path)
    pages = []
    for i, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        pages.append(f"\n===== PAGE {i} =====\n{text}")
    full = "".join(pages)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(full)
    return full, len(reader.pages)


def search(txt_path, terms, context=120):
    with open(txt_path, encoding="utf-8") as f:
        text = f.read()
    chunks = re.split(r"\n===== PAGE (\d+) =====\n", text)
    # chunks: [before, pageno, pagecontent, pageno, pagecontent, ...]
    pages = []
    for i in range(1, len(chunks), 2):
        pages.append((int(chunks[i]), chunks[i + 1]))
    for term in terms:
        print(f"\n### {term}")
        found = 0
        for pno, content in pages:
            flat = re.sub(r"\s+", " ", content)
            for m in re.finditer(re.escape(term), flat, re.I):
                s = max(0, m.start() - context)
                e = min(len(flat), m.end() + context)
                print(f"p.{pno}: ...{flat[s:e]}...")
                found += 1
                if found >= 12:
                    break
            if found >= 12:
                break
        if not found:
            print("  (not found)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("text")
    t.add_argument("pdf")
    t.add_argument("-o", "--out")
    s = sub.add_parser("search")
    s.add_argument("txt")
    s.add_argument("terms", nargs="+")
    args = ap.parse_args()
    if args.cmd == "text":
        out = args.out or args.pdf.replace(".pdf", ".txt")
        full, n = extract(args.pdf, out)
        print(f"{args.pdf}: {n} pages, {len(full)} chars -> {out}")
    else:
        search(args.txt, args.terms)


if __name__ == "__main__":
    main()
