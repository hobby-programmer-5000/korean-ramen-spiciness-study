"""
Official YouTube Data API v3 Comment Collector (v2 — Confound-Filtered Pure Review & Comparison Corpus).
- Excludes viral recipe-transformation videos (라볶이, 육개장, 레시피, 변신, 미친, 10배) to avoid
  confounding base product evaluations with added oil/butter/MSG recipes.
- Strips author names and channel IDs immediately at ingestion (fully anonymized).
- Loads YOUTUBE_API_KEY from ~/.env or environment variables (never prints the key).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

API_BASE = "https://www.googleapis.com/youtube/v3"

PRODUCT_QUERIES: dict[str, list[str]] = {
    "진라면 순한맛": [
        "진라면 순한맛 리뷰",
        "진라면 순한맛 후기",
        "진라면 순한맛 매운맛 비교",
        "진라면 순한맛 왜",
    ],
    "진라면 매운맛": [
        "진라면 매운맛 리뷰",
        "진라면 매운맛 신라면 비교",
        "진라면 매운맛 후기",
        "진라면 매운맛 먹방",
    ],
    "안성탕면": [
        "안성탕면 리뷰",
        "안성탕면 후기",
        "안성탕면 맛 비교",
        "안성탕면 싫어 OR 좋아",
    ],
    "사리곰탕면": [
        "사리곰탕면 리뷰",
        "사리곰탕 후기",
        "사리곰탕면 먹방",
        "사리곰탕 비교",
    ],
}

EXCLUDE_TITLE_TERMS = [
    "레시피", "라볶이", "육개장", "변신", "10배", "미친", "만드는법", "만드는 법",
    "끓이는법", "끓이는 법", "꿀팁", "조합", "요리", "성시경", "백종원", "약간매운맛", "중간맛",
]

URL_RE = re.compile(r"https?://\S+|www\.\S+", re.I)
WS_RE = re.compile(r"\s+")


def load_api_key() -> str:
    env_home = Path.home() / ".env"
    if env_home.exists():
        load_dotenv(env_home, override=False)
    load_dotenv(BASE_DIR / ".env", override=False)
    key = os.getenv("YOUTUBE_API_KEY", "").strip()
    if not key:
        sys.stderr.write("ERROR: YOUTUBE_API_KEY is not set.\n")
        sys.exit(2)
    return key


def search_videos(api_key: str, query: str, max_results: int = 8) -> list[dict]:
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "relevanceLanguage": "ko",
        "regionCode": "KR",
        "order": "relevance",
        "maxResults": max_results,
        "key": api_key,
    }
    resp = requests.get(f"{API_BASE}/search", params=params, timeout=20)
    if resp.status_code != 200:
        raise RuntimeError(f"search.list failed ({resp.status_code}): {resp.text[:300]}")
    results = []
    for it in resp.json().get("items", []):
        vid = (it.get("id") or {}).get("videoId")
        snip = it.get("snippet") or {}
        if vid:
            results.append({
                "video_id": vid,
                "title": snip.get("title", ""),
                "published_at": snip.get("publishedAt", ""),
            })
    return results


def fetch_video_comments(api_key: str, video_id: str, max_comments: int = 120) -> list[dict]:
    collected: list[dict] = []
    next_token = None
    while len(collected) < max_comments:
        params = {
            "part": "snippet",
            "videoId": video_id,
            "maxResults": min(100, max_comments - len(collected)),
            "order": "relevance",
            "textFormat": "plainText",
            "key": api_key,
        }
        if next_token:
            params["pageToken"] = next_token
        resp = requests.get(f"{API_BASE}/commentThreads", params=params, timeout=20)
        if resp.status_code == 403 and "commentsDisabled" in resp.text:
            break
        if resp.status_code != 200:
            break
        data = resp.json()
        for it in data.get("items", []):
            top = ((it.get("snippet") or {}).get("topLevelComment") or {}).get("snippet") or {}
            clean = WS_RE.sub(" ", top.get("textDisplay", "") or "").strip()
            if not clean or len(clean) < 6 or URL_RE.search(clean):
                continue
            collected.append({
                "video_id": video_id,
                "published_at": (top.get("publishedAt") or "")[:10],
                "like_count": int(top.get("likeCount") or 0),
                "text": clean,
            })
        next_token = data.get("nextPageToken")
        if not next_token:
            break
        time.sleep(0.08)
    return collected


def filter_clean_review_title(product: str, title: str) -> bool:
    t = title.lower()
    if any(ex in t for ex in EXCLUDE_TITLE_TERMS):
        return False
    tc = t.replace(" ", "")
    if product == "진라면 순한맛":
        return "진라면" in tc and ("순한" in tc or "진순" in tc)
    if product == "진라면 매운맛":
        return "진라면" in tc and ("매운" in tc or "진매" in tc) and "순한" not in tc
    if product == "안성탕면":
        return "안성탕면" in tc
    if product == "사리곰탕면":
        return "사리곰탕" in tc
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Collect confound-filtered YouTube ramen review comments")
    parser.add_argument("--per-product", type=int, default=600)
    parser.add_argument("--max-per-video", type=int, default=120)
    parser.add_argument("--out-csv", type=Path, default=DATA_DIR / "youtube_ramen_reviews_clean.csv")
    parser.add_argument("--out-meta", type=Path, default=DATA_DIR / "youtube_collection_clean_meta.json")
    args = parser.parse_args()

    api_key = load_api_key()
    all_rows: list[dict] = []
    meta: dict = {
        "source": "YouTube Data API v3 (confound-filtered pure review/comparison corpus)",
        "excluded_title_terms": EXCLUDE_TITLE_TERMS,
        "anonymized": True,
        "target_per_product": args.per_product,
        "max_per_video": args.max_per_video,
        "products": {},
    }

    for product, queries in PRODUCT_QUERIES.items():
        seen_vids: set[str] = set()
        candidate_videos: list[dict] = []
        for q in queries:
            for v in search_videos(api_key, q, max_results=8):
                if v["video_id"] not in seen_vids and filter_clean_review_title(product, v["title"]):
                    seen_vids.add(v["video_id"])
                    candidate_videos.append(v)
            time.sleep(0.1)

        seen_hashes: set[str] = set()
        prod_rows: list[dict] = []
        used_videos: list[dict] = []

        for v in candidate_videos:
            if len(prod_rows) >= args.per_product:
                break
            need = min(args.max_per_video, args.per_product - len(prod_rows))
            cmts = fetch_video_comments(api_key, v["video_id"], max_comments=need + 15)
            added = 0
            for c in cmts:
                if len(prod_rows) >= args.per_product:
                    break
                h = hashlib.sha256(c["text"].encode("utf-8")).hexdigest()[:16]
                if h in seen_hashes:
                    continue
                seen_hashes.add(h)
                prod_rows.append({
                    "product": product,
                    "video_id": c["video_id"],
                    "published_at": c["published_at"],
                    "like_count": c["like_count"],
                    "text": c["text"],
                })
                added += 1
            if added > 0:
                used_videos.append({"video_id": v["video_id"], "title": v["title"], "comments_collected": added})

        all_rows.extend(prod_rows)
        meta["products"][product] = {
            "n_comments": len(prod_rows),
            "n_videos": len(used_videos),
            "videos": used_videos,
        }
        print(f"[{product}] collected {len(prod_rows)} clean comments from {len(used_videos)} videos")

    with args.out_csv.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["product", "video_id", "published_at", "like_count", "text"])
        writer.writeheader()
        writer.writerows(all_rows)

    meta["total_comments"] = len(all_rows)
    args.out_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"DONE: saved {len(all_rows)} clean comments to {args.out_csv}")


if __name__ == "__main__":
    main()
