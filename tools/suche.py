#!/usr/bin/env python3
"""전체 사이트맵과 검색엔진 알림

  python3 tools/suche.py sitemap              세 저장소에 올라가 있는 sitemap.xml을 읽어 이 저장소의 sitemap.xml을 새로 만듭니다
  python3 tools/suche.py sitemap --lokal D    인터넷 대신 D/SODA-Lehrwerk/sitemap.xml 같은 파일을 읽습니다
  python3 tools/suche.py melden               마지막 커밋의 sitemap.xml과 비교해, 새로 생기거나 바뀐 주소를 빙, 네이버 등에 알립니다(IndexNow)
  python3 tools/suche.py melden --alle        모든 주소를 알립니다

GitHub 작업(.github/workflows/suche.yml)이 날마다 두 명령을 차례로 실행합니다. 손으로 돌릴 일은 없습니다.
구글은 IndexNow를 받지 않습니다. 구글은 서치 콘솔에 제출한 sitemap.xml을 스스로 읽습니다.
"""
import datetime
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "sophiadeutschakademie.github.io"
SITE = "https://%s/" % HOST
QUELLEN = ["SODA-Lehrwerk", "SODA-Goethe", "SODA-TELC"]        # sitemap.xml을 읽을 저장소. 새 저장소를 만들면 여기에 적습니다
KEY = "24a40f91bc8fdc2f637bf34bb5012fe2"                          # IndexNow 열쇠. 같은 이름의 txt 파일이 이 저장소 맨 위에 있어야 합니다(공개해도 되는 값입니다)
DIENST = "https://api.indexnow.org/indexnow"      # 한 곳에 알리면 IndexNow에 참여하는 검색엔진(빙, 네이버 등)이 주소를 함께 받습니다
MAP = os.path.join(ROOT, "sitemap.xml")
ZEILE = re.compile(r"<url><loc>([^<]+)</loc><lastmod>([^<]+)</lastmod><priority>([^<]+)</priority></url>")


def hole(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "SODA-Sitemap/1.0 (+%s)" % SITE, "Cache-Control": "no-cache"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return r.read().decode("utf-8")
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            print("  읽지 못함 (%d번째): %s · %s" % (i + 1, url, e))
            time.sleep(5 * (i + 1))
    return None


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True).stdout


def sitemap(lokal=None):
    alt = ZEILE.findall(open(MAP, encoding="utf-8").read()) if os.path.exists(MAP) else []
    start = git("log", "-1", "--format=%cs", "--", "index.html").strip()
    if git("rev-parse", "--is-shallow-repository").strip() != "false":
        start = dict((u, d) for u, d, _ in alt).get(SITE, start)     # 얕은 복제에서는 git log의 날짜가 맞지 않습니다
    urls = [(SITE, start or datetime.date.today().isoformat(), "1.0")]
    for q in QUELLEN:
        base = SITE + q + "/"
        if lokal:
            text = open(os.path.join(lokal, q, "sitemap.xml"), encoding="utf-8").read()
        else:
            text = hole(base + "sitemap.xml")
        neu = [z for z in ZEILE.findall(text or "") if z[0].startswith(base)]
        vorher = [z for z in alt if z[0].startswith(base)]
        if not neu or len(neu) < len(vorher) / 2:      # 못 읽었거나 갑자기 절반 넘게 줄었으면 잘못된 파일로 보고 예전 것을 그대로 둡니다
            print("%s: 주소 %d개 → 예전 것 %d개를 그대로 씁니다" % (q, len(neu), len(vorher)))
            neu = vorher
        print("%s: %d개" % (q, len(neu)))
        urls += neu
    gesehen, aus = set(), []
    for z in urls:
        if z[0] not in gesehen:
            gesehen.add(z[0])
            aus.append("  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % z)
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(aus) + "\n</urlset>\n"
    open(MAP, "w", encoding="utf-8").write(xml)
    print("sitemap.xml: 주소 %d개" % len(aus))


def melden(alle=False):
    neu = {u: d for u, d, _ in ZEILE.findall(open(MAP, encoding="utf-8").read())}
    alt = {} if alle else {u: d for u, d, _ in ZEILE.findall(git("show", "HEAD:sitemap.xml"))}
    urls = [u for u, d in neu.items() if alt.get(u) != d] + [u for u in alt if u not in neu]
    text = "새로 생기거나 바뀐 주소 %d개 (전체 %d개)" % (len(urls), len(neu))
    print(text)
    zeilen = ["### 검색엔진 알림", "", text]
    if urls:
        for i in range(20):                             # 열쇠 파일이 올라가 있어야 받아 줍니다(처음 한 번은 Pages 배포를 기다립니다)
            if (hole(SITE + KEY + ".txt", 1) or "").strip() == KEY:
                break
            time.sleep(30)
        for i in range(0, len(urls), 9000):
            teil = urls[i:i + 9000]
            body = json.dumps({"host": HOST, "key": KEY, "keyLocation": SITE + KEY + ".txt", "urlList": teil}).encode()
            req = urllib.request.Request(DIENST, data=body, headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "SODA-Sitemap/1.0 (+%s)" % SITE})
            try:
                with urllib.request.urlopen(req, timeout=60) as r:
                    erg = "받음 (%d)" % r.status
            except urllib.error.HTTPError as e:
                erg = "거절 (%d) %s" % (e.code, e.read()[:200].decode("utf-8", "replace"))
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                erg = "연결 안 됨: %s" % e
            print("IndexNow: %d개 → %s" % (len(teil), erg))
            zeilen.append("- IndexNow: %d개 → %s" % (len(teil), erg))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write("\n".join(zeilen) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["sitemap"]:
        sitemap(a[2] if a[1:2] == ["--lokal"] else None)
    elif a[:1] == ["melden"]:
        melden("--alle" in a)
    else:
        sys.exit(__doc__)
