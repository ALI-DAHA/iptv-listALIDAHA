import urllib.request

SOURCE_URLS = [
    "https://iptv-org.github.io/iptv/languages/ara.m3u",
    "https://iptv-org.github.io/iptv/categories/kids.m3u",
    "https://iptv-org.github.io/iptv/categories/animation.m3u",
    "https://iptv-org.github.io/iptv/countries/dz.m3u",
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
}

out = ["#EXTM3U"]
seen_urls = set()

for src in SOURCE_URLS:
    try:
        req = urllib.request.urlopen(src, timeout=30)
        lines = req.read().decode("utf-8", errors="ignore").splitlines()
    except Exception:
        continue

    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#EXTINF:") and i + 1 < len(lines):
            low = line.lower()
            # جمع الأسطر الإضافية مثل #EXTVLCOPT إن وجدت قبل الرابط
            j = i + 1
            extra_opts = []
            while j < len(lines) and lines[j].strip().startswith("#"):
                extra_opts.append(lines[j].strip())
                j += 1
            if j < len(lines):
                url = lines[j].strip()
                if any(f'tvg-id="{tid}"' in low for tid in TARGET_IDS) and url not in seen_urls:
                    seen_urls.add(url)
                    out.append(line)
                    out.extend(extra_opts)
                    out.append(url)
                i = j + 1
            else:
                i += 1
        else:
            i += 1

with open("channelsDAHA.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(out) + "\n")
