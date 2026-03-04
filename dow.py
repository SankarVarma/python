#!/usr/bin/env python3
# insta_downloader.py
import requests
from bs4 import BeautifulSoup
import re
import sys
import os

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36"
}

def fetch_html(url):
    r = requests.get(url, headers=HEADERS, timeout=15)
    r.raise_for_status()
    return r.text

def extract_video_url(html):
    soup = BeautifulSoup(html, "html.parser")

    # 1) Try meta og:video
    meta = soup.find("meta", property="og:video")
    if meta and meta.get("content"):
        return meta["content"]

    # 2) Try application/ld+json (structured data)
    for s in soup.find_all("script", type="application/ld+json"):
        try:
            txt = s.string
            if not txt:
                continue
            m = re.search(r'"contentUrl"\s*:\s*"([^"]+)"', txt)
            if m:
                return m.group(1).replace("\\u0026", "&")
        except Exception:
            continue

    # 3) Search for "video_url" or "video" keys in embedded JSON
    # This is more brittle but often works
    m = re.search(r'"video_url"\s*:\s*"([^"]+)"', html)
    if m:
        return m.group(1).replace("\\u0026", "&")

    # Some pages embed JSON with "display_resources" etc. Look for "contentUrl"
    m = re.search(r'"contentUrl"\s*:\s*"([^"]+)"', html)
    if m:
        return m.group(1).replace("\\u0026", "&")

    # 4) As last resort search for og:video:url or direct <video> tags
    meta2 = soup.find("meta", property="og:video:url")
    if meta2 and meta2.get("content"):
        return meta2["content"]

    vid_tag = soup.find("video")
    if vid_tag and vid_tag.get("src"):
        return vid_tag["src"]

    return None

def download(url, out_path):
    with requests.get(url, headers=HEADERS, stream=True, timeout=30) as r:
        r.raise_for_status()
        total = r.headers.get('content-length')
        with open(out_path, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

def main():
    if len(sys.argv) < 2:
        print("Usage: python insta_downloader.py <instagram-post-url> [output_filename.mp4]")
        return
    post_url = sys.argv[1]
    out_file = sys.argv[2] if len(sys.argv) >= 3 else None

    html = fetch_html(post_url)
    video_url = extract_video_url(html)

    if not video_url:
        print("Could not find a video URL. The post might be private, a carousel, or Instagram changed their page format.")
        return

    if not out_file:
        # guess filename from post path
        basename = os.path.basename(post_url.rstrip("/"))
        if not basename:
            basename = "instagram_video"
        out_file = f"{basename}.mp4"

    print("Found video URL:", video_url)
    print("Downloading to", out_file)
    download(video_url, out_file)
    print("Done.")

if __name__ == "__main__":
    main()
