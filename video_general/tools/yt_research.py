"""
yt_research.py — Công cụ nghiên cứu Outlier YouTube & trích xuất bình luận bằng yt-dlp (0 đồng).

Cách dùng:
  # Kiểm tra chỉ số outlier của 1 video & xuất 200 bình luận:
  python tools/yt_research.py --url "https://www.youtube.com/watch?v=..." --comments 200 --out research.md

  # Tìm video theo từ khóa và tính tỷ lệ views / channel_follower_count:
  python tools/yt_research.py --search "ai video workflow" --limit 10
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def run_ytdlp_json(args_list):
    cmd = ["yt-dlp", "--skip-download", "--no-warnings", *args_list]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 and not res.stdout.strip():
        raise RuntimeError(res.stderr.strip() or f"yt-dlp exited with code {res.returncode}")
    return res.stdout


def format_outlier_line(info):
    views = info.get("view_count") or 0
    subs = info.get("channel_follower_count") or 0
    ratio = round(views / subs, 1) if subs > 0 else None
    ratio_str = f"{ratio}x" if ratio is not None else "N/A"
    flag = " [OUTLIER >=30x]" if ratio is not None and ratio >= 30 else ""
    return {
        "title": info.get("title", ""),
        "channel": info.get("channel") or info.get("uploader") or "",
        "subs": subs,
        "views": views,
        "ratio": ratio,
        "ratio_str": ratio_str,
        "flag": flag,
        "upload_date": info.get("upload_date", ""),
        "duration": info.get("duration_string", ""),
        "url": info.get("webpage_url") or info.get("original_url") or "",
    }


def inspect_video(url, max_comments=0, out_path=None):
    yt_args = ["--dump-single-json"]
    if max_comments > 0:
        yt_args += ["--write-comments", "--extractor-args", f"youtube:max_comments={max_comments},all,100"]
    yt_args.append(url)

    raw = run_ytdlp_json(yt_args)
    info = json.loads(raw)
    summary = format_outlier_line(info)

    lines = [
        f"# YouTube Research: {summary['title']}",
        "",
        f"- **URL:** {summary['url']}",
        f"- **Kênh:** {summary['channel']} ({summary['subs']:,} subscribers)",
        f"- **Lượt xem:** {summary['views']:,} views",
        f"- **Outlier Ratio (Views/Subs):** {summary['ratio_str']}{summary['flag']}",
        f"- **Ngày đăng:** {summary['upload_date']} · **Thời lượng:** {summary['duration']}",
        "",
    ]

    comments = info.get("comments") or []
    if max_comments > 0:
        lines.append(f"## Bình luận trích xuất ({len(comments)}/{max_comments})")
        lines.append("")
        # Sort by like_count descending so highest-signal pain points appear first
        comments_sorted = sorted(comments, key=lambda c: c.get("like_count") or 0, reverse=True)
        for idx, c in enumerate(comments_sorted[:max_comments], 1):
            likes = c.get("like_count") or 0
            author = c.get("author") or "anon"
            text = (c.get("text") or "").replace("\r\n", " ").replace("\n", " ").strip()
            lines.append(f"{idx}. [{likes} likes | {author}] {text}")

    report = "\n".join(lines)
    if out_path:
        p = Path(out_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(report, encoding="utf-8")
        print(f"Đã ghi báo cáo vào: {p} ({len(comments)} bình luận)")
    else:
        print(report)


def search_outliers(query, limit=10):
    raw = run_ytdlp_json(["--dump-json", f"ytsearch{limit}:{query}"])
    items = []
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            items.append(format_outlier_line(json.loads(line)))
        except json.JSONDecodeError:
            continue

    items.sort(key=lambda x: (x["ratio"] if x["ratio"] is not None else -1), reverse=True)
    print(f"=== Kết quả tìm kiếm '{query}' (xếp theo Outlier Ratio) ===")
    for i, it in enumerate(items, 1):
        print(
            f"{i:2d}. [{it['ratio_str']}{it['flag']}] {it['views']:,} views / {it['subs']:,} subs "
            f"| {it['channel']} | {it['title']}\n    {it['url']}"
        )


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="YouTube Outlier & Comment Mining (yt-dlp)")
    parser.add_argument("--url", help="URL video YouTube cần phân tích")
    parser.add_argument("--comments", type=int, default=0, help="Số bình luận cần lấy (vd: 200)")
    parser.add_argument("--out", help="File markdown đầu ra")
    parser.add_argument("--search", help="Từ khóa tìm kiếm video trên YouTube")
    parser.add_argument("--limit", type=int, default=10, help="Số video tối đa khi tìm kiếm (mặc định: 10)")
    args = parser.parse_args()

    if args.url:
        inspect_video(args.url, max_comments=args.comments, out_path=args.out)
    elif args.search:
        search_outliers(args.search, limit=args.limit)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
