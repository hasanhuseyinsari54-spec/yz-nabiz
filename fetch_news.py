import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

RSS_URLS = [
    "https://news.google.com/rss/search?q=yapay+zeka+OR+AI+when:1d&hl=tr&gl=TR&ceid=TR:tr",
    "https://webrazzi.com/tag/yapay-zeka/feed/",
    "https://shiftdelete.net/etiket/yapay-zeka/feed",
]

items = []
for idx, url in enumerate(RSS_URLS):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            xml_data = resp.read()
        root = ET.fromstring(xml_data)
        for node in root.findall(".//item")[:8]:
            title = (node.findtext("title") or "").strip()
            link = (node.findtext("link") or "").strip()
            pub_date = (node.findtext("pubDate") or "").strip()
            if title and link:
                items.append({
                    "id": f"news-{idx}-{len(items)}",
                    "title": title,
                    "link": link,
                    "pubDate": pub_date,
                    "source": "YZ Nabız Akışı",
                })
    except Exception as exc:
        print(f"Kaynak okunamadi ({url}): {exc}")

payload = {
    "updatedAt": datetime.now(timezone.utc).isoformat(),
    "count": len(items),
    "articles": items[:20],
}

with open("news.json", "w", encoding="utf-8") as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)
