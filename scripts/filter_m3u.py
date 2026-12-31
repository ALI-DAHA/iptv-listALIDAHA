import os
import urllib.request

SOURCE_URLS = [
    "https://iptv-org.github.io/iptv/languages/ara.m3u",
    "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "https://iptv-org.github.io/iptv/categories/animation.m3u",
    "https://iptv-org.github.io/iptv/categories/movies.m3u",
    "https://iptv-org.github.io/iptv/countries/dz.m3u",
    "https://iptv-org.github.io/iptv/countries/sa.m3u",
]

TARGET_IDS = {
    "mbc3.ae@sd",
    "4kidstv.dz@sd",
    "amouyazidtv.dz@sd",
    "babytv.uk@mena",
    "cartoonnetworkarabic.ae@sd",
    "cartoonitomena.uk@sd",
    "cartoonclassics.ru@sd",
    "tahatv.lb@sd",
    "tomandjerry.do@hd",
    "tortuesninjatv.us@ca",
    "nicktoonsarabia.ae@sd",
    "spacetoonarabic.ae@sd",
    "plutotvsuperkids.de@fr",
    "nickelodeonarabia.ae@sd",
    "nickjrarabia.ae@sd",
    "mbcmax.sa@sd",
    "mbc2.ae@sd",
    "mbcaction.ae@sd",
    "nessmaeljadida.tn@sd",
    "nationalgeographicmiddleeast.uk@sd",
    "aljazeera.qa@arabic",
    "ajyaltv.ps@sd",
    "majidkidstv.ae@sd",
    "majidkidstv.ae@hd",
    "jeemtv.qa@sd",
    "jeemtv.qa@hd",
    "baraem.qa@sd",
    "baraem.qa@hd",
    "toyoraljanah.jo@sd",
    "toyoraljanah.jo@hd",
    "karameesh.jo@sd",
    "noonkids.jo@sd",
    "semsemtv.sa@sd",
}


def fetch_lines_url(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read().decode("utf-8", errors="ignore").splitlines()
    except Exception:
        return []


def fetch_lines_file(path):
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read().splitlines()
    except Exception:
        return []


def parse_entries(lines):
    entries = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i].strip()
        if line.startswith("#EXTINF:"):
            extinf = line
            opts = []
            j = i + 1
            while j < n and lines[j].strip().startswith("#"):
                opts.append(lines[j].strip())
                j += 1
            if j < n:
                url = lines[j].strip()
                entries.append((extinf, opts, url))
                i = j + 1
            else:
                i += 1
        else:
            i += 1
    return entries


all_entries = []
for src in SOURCE_URLS:
    all_entries.extend(parse_entries(fetch_lines_url(src)))

out = ["#EXTM3U"]
seen_urls = set()
matched_ids = set()

for extinf, opts, url in all_entries:
    low = extinf.lower()
    for tid in TARGET_IDS:
        needle = 'tvg-id="' + tid + '"'
        if needle in low and url not in seen_urls:
            seen_urls.add(url)
            matched_ids.add(tid)
            out.append(extinf)
            out.extend(opts)
            out.append(url)
            break

if "mbcmax.sa@sd" not in matched_ids:
    for extinf, opts, url in all_entries:
        if "mbc max" in extinf.lower() and url not in seen_urls:
            seen_urls.add(url)
            matched_ids.add("mbcmax.sa@sd")
            out.append(extinf)
            out.extend(opts)
            out.append(url)
            break

for extinf, opts, url in parse_entries(fetch_lines_file("fallback.m3u")):
    if url and url not in seen_urls:
        seen_urls.add(url)
        out.append(extinf)
        out.extend(opts)
        out.append(url)

with open("channelsDAHA.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")

print("fallback exists:", os.path.exists("fallback.m3u"), "entries:", len(seen_urls))
