import json, os, urllib.request
from datetime import datetime, timedelta, timezone

LEAGUES = {"PL":"خولی ئینگلیزی","PD":"خولی ئیسپانی","SA":"خولی ئیتاڵی","BL1":"خولی ئەڵمانی","FL1":"خولی فەڕەنسی","CL":"چامپیۆنز لیگ","DED":"خولی هۆڵەندی","PPL":"خولی پورتوگالی","ELC":"چامپیۆنشیپ","BSA":"خولی بەڕازیل","EC":"یۆرۆ","WC":"مۆندیال"}
TEAMS = {"Arsenal":"ئارسناڵ","Aston Villa":"ئەستۆن ڤیلا","Chelsea":"چێڵسی","Liverpool":"لیڤەرپووڵ","Man City":"مانچستەر سیتی","Man United":"مانچستەر یونایتد","Newcastle":"نیوکاسڵ","Tottenham":"تۆتنهام","Barça":"بەرشلۆنە","Real Madrid":"ڕیاڵ مەدرید","Atleti":"ئەتلێتیکۆ مەدرید","Juventus":"یوڤانتۆس","Inter":"ئینتەر","Milan":"میلان","Napoli":"ناپۆلی","Roma":"ڕۆما","Bayern":"بایرن میونخ","Dortmund":"دۆرتمۆند","PSG":"پاریس سان جێرمان"}

def name(t):
    n = t.get("shortName") or t.get("name") or "دیاری نەکراوە"
    return TEAMS.get(n, n)

def convert(data):
    out = []
    for m in data["matches"]:
        k = datetime.strptime(m["utcDate"], "%Y-%m-%dT%H:%M:%SZ") + timedelta(hours=3)
        c, h, a, s = m["competition"], m["homeTeam"], m["awayTeam"], m["score"]["fullTime"]
        out.append({"date": k.strftime("%Y-%m-%d"), "t": k.strftime("%H:%M"),
            "a": name(h), "b": name(a), "league": LEAGUES.get(c["code"], c["name"]),
            "logoA": h.get("crest"), "logoB": a.get("crest"),
            "status": m["status"], "sa": s["home"], "sb": s["away"]})
    return out

if __name__ == "__main__":
    now = datetime.now(timezone.utc)
    url = "https://api.football-data.org/v4/matches?dateFrom=%s&dateTo=%s" % (
        (now - timedelta(days=1)).date(), (now + timedelta(days=2)).date())
    req = urllib.request.Request(url, headers={"X-Auth-Token": os.environ["FD_KEY"]})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    with open("matches.json", "w", encoding="utf-8") as f:
        json.dump(convert(data), f, ensure_ascii=False, indent=1)
