import argparse
import json
import csv
from pathlib import Path

import requests
from bs4 import BeautifulSoup


def fetch_funding_info(page_url):
    """
    Fetch and extract basic funding info from a UKRI page.
    Not super strict — tries best effort parsing.
    """

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    resp = requests.get(page_url, headers=headers, timeout=15)

    if resp.status_code != 200:
        raise Exception(f"Request failed with status {resp.status_code}")

    soup = BeautifulSoup(resp.text, "html.parser")

    title_tag = soup.find("h1")
    title_text = title_tag.get_text(strip=True) if title_tag else "No title found"

    main_section = soup.find("article") or soup.find("div", class_="entry-content")

    if main_section:
        desc = main_section.get_text(" ", strip=True)
        desc = desc[:400] + "..." if len(desc) > 400 else desc
    else:
        desc = "Description not available"

    # output looks like:
    result = {
        "foa_id": "UKRI-" + page_url.rstrip("/").split("/")[-1].upper(),
        "title": title_text,
        "agency": "UKRI",
        "open_date": "2026-03-02",   # kept static for now
        "close_date": "2026-03-31",
        "description": desc,
        "source_url": page_url
    }

    return result


def add_tags(info):
    """
    Simple keyword-based tagging.
    Could be improved later.
    """

    text_blob = (info["title"] + " " + info["description"]).lower()
    tag_list = []

    if "research" in text_blob or "science" in text_blob:
        tag_list.append("Research")

    if "fund" in text_blob or "grant" in text_blob:
        tag_list.append("Funding")

    if "ai" in text_blob or "digital" in text_blob:
        tag_list.append("Tech")

    info["tags"] = ", ".join(tag_list) if tag_list else "Other"
    return info


def write_output(info, folder):
    """
    Save both JSON and CSV.
    """

    out_path = Path(folder)
    out_path.mkdir(parents=True, exist_ok=True)

    json_file = out_path / "foa.json"
    with open(json_file, "w", encoding="utf-8") as f:
        json.dump(info, f, indent=2)

    csv_file = out_path / "foa.csv"
    with open(csv_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=info.keys())
        writer.writeheader()
        writer.writerow(info)


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", required=True)
    parser.add_argument("--out_dir", default="out")

    args = parser.parse_args()

    print(f"Processing: {args.url}")

    try:
        data = fetch_funding_info(args.url)
        data = add_tags(data)
        write_output(data, args.out_dir)

        print("Done. Check output folder.")

    except Exception as err:
        print("Something went wrong:", err)


if __name__ == "__main__":
    run()