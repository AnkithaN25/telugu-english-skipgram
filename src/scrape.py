"""
YouTube comment scraper for Telugu-English code-switched data.

Scrapes comments from a list of Telugu YouTube videos and saves them to
data/comments.txt. Comments are sorted by top (sort_by=0).

Usage
-----
    python3 src/scrape.py
    python3 src/scrape.py --output data/comments.txt
"""

import argparse
import os
from youtube_comment_downloader import YoutubeCommentDownloader

# 30 Telugu YouTube videos covering a range of topics (music, comedy, vlogs)
# to ensure diverse vocabulary in the code-switched corpus
VIDEO_URLS = [
    "https://www.youtube.com/watch?v=iJF9AHeZVao",
    "https://www.youtube.com/watch?v=HXx2vF3L1VM",
    "https://www.youtube.com/watch?v=q2KdzXF_svA",
    "https://www.youtube.com/watch?v=FS8UpWayBeQ",
    "https://www.youtube.com/watch?v=6Qo9Un68GfE",
    "https://www.youtube.com/watch?v=KR8dx9sKfA8",
    "https://www.youtube.com/watch?v=zTLlko4PUnw",
    "https://www.youtube.com/watch?v=I16T-dbgUKI",
    "https://www.youtube.com/watch?v=-rTd45tuG64",
    "https://www.youtube.com/watch?v=Q_C6OwY0qUc",
    "https://www.youtube.com/watch?v=OZMFZKRSE8Q",
    "https://www.youtube.com/watch?v=bRl46hzFFls",
    "https://www.youtube.com/watch?v=f5iblft1XPc",
    "https://www.youtube.com/watch?v=oGd3VmBCYK0",
    "https://www.youtube.com/watch?v=MAyFJ5BThd0",
    "https://www.youtube.com/watch?v=W0OqqkXP2_c",
    "https://www.youtube.com/watch?v=FyTzpIlE6wk",
    "https://www.youtube.com/watch?v=5U1RxhEhu2I",
    "https://www.youtube.com/watch?v=6LMLKwGFrFw",
    "https://www.youtube.com/watch?v=AEYgIyZi_z4",
    "https://www.youtube.com/watch?v=GnbnkyVyXyE",
    "https://www.youtube.com/watch?v=0Rs2iKxWNvM",
    "https://www.youtube.com/watch?v=pDYdyYLOqfQ",
    "https://www.youtube.com/watch?v=uVooe68SNN8",
    "https://www.youtube.com/watch?v=gQVacbc2FH8",
    "https://www.youtube.com/watch?v=PCcaPS3QTeM",
    "https://www.youtube.com/watch?v=IOopJ-PDpac",
    "https://www.youtube.com/watch?v=iesUpsk_Vdk",
    "https://www.youtube.com/watch?v=PpiGEYlZ12M",
    "https://www.youtube.com/watch?v=QY42ncCdB4E",
]


def scrape_comments(video_urls: list[str], output_path: str) -> int:
    """
    Scrape comments from all video URLs and write to output_path.

    Args:
        video_urls:  List of YouTube video URLs.
        output_path: File path to write raw comments (one per line).

    Returns:
        Total number of comments collected.
    """
    downloader = YoutubeCommentDownloader()
    comments = []

    for i, url in enumerate(video_urls, 1):
        print(f"[{i}/{len(video_urls)}] Scraping: {url}")
        try:
            for comment in downloader.get_comments_from_url(url, sort_by=0):
                comments.append(comment["text"])
        except Exception as e:
            print(f"  Warning: failed to scrape {url} — {e}")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        for comment in comments:
            f.write(comment + "\n")

    print(f"\nSaved {len(comments)} comments → {output_path}")
    return len(comments)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape Telugu-English YouTube comments.")
    parser.add_argument("--output", default="data/comments.txt",
                        help="Output file path (default: data/comments.txt)")
    args = parser.parse_args()
    scrape_comments(VIDEO_URLS, args.output)
