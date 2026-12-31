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
    "majidkidstv.ae@sd",
    "majidkidstv.ae@hd",
    "jeemtv.qa@sd",
    "jeemtv.qa@hd",
    "baraem.qa@sd",
    "baraem.qa@hd",
    "toyoraljanah.jo@sd",
    "toyoraljanah.jo@hd",
    "karameesh.jo@sd",
    "ajyaltv.sa@sd",
    "noonkids.jo@sd",
    "semsemtv.sa@sd",
}

def fetch_lines(url):
    try:
        req = urllib.request.urlopen(url, timeout=30)
        return req.read().decode("utf-8", errors="ignore").splitlines()
    except Exception:
        return []

out = ["#EXTM3U"]
seen_urls = set()
found_ids = set()

for src in SOURCE_URLS:
    lines = fetch_lines(src)
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#EXTINF:") and i + 1 < len(lines):
            low = line.lower()
            j = i + 1
            opts = []
            while j < len(lines) and lines[j].strip().startswith("#"):
                opts.append(lines[j].strip())
                j += 1
            if j < len(lines):
                url = lines[j].strip()
                for tid in TARGET_IDS:
                    if f'tvg-id="{tid}"' in low and url not in seen_urls:
                        seen_urls.add(url)
                        found_ids.add(tid)
                        out.append(line)
                        out.extend(opts)
                        out.append(url)
                        break
                i = j + 1
            else:
                i += 1
        else:
            i += 1

if "mbcmax.sa@sd" not in found_ids:
    for src in SOURCE_URLS:
        lines = fetch_lines(src)
        for idx, line in enumerate(lines):
            if line.startswith("#EXTINF:") and "mbc max" in line.lower() and idx + 1 < len(lines):
                url = lines[idx + 1].strip()
                if url not in seen_urls:
                    seen_urls.add(url)
                    out.append(line)
                    out.append(url)
                    break

with open("channelsDAHA.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
