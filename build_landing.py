"""Mapinjo tanıtım sayfasını üretir: / (EN) ve /tr/ (TR).
Çalıştır: python3 build_landing.py
Hukuk sayfaları (privacy/, terms/, support/, delete-account/) bu betikle değişmez; Acer'daki travelogue reposundan üretilir.
Mağaza bağlantıları gelince STORE_* değişkenlerini doldurup yeniden çalıştır.
"""
from pathlib import Path

ROOT = Path(__file__).parent
STORE_IOS = "https://apps.apple.com/tr/app/id6831568303"  # şimdilik yalnız Türkiye App Store
STORE_ANDROID = ""  # Google Play yayınından sonra
WEB_APP = ""        # https://app.mapinjo.com yayına girince

T = {
    "en": {
        "lang": "en", "other": "tr/", "other_label": "Türkçe", "base": "",
        "title": "Mapinjo: plan trips together, keep every memory",
        "desc": "Mapinjo is a travel planner and journal. Plan day by day on a map with friends, keep reservations in one place, and turn the trip into a journal and stories.",
        "tagline": "Plan it. Live it. Share it.",
        "lead": "A travel planner and journal in one app. Plan day by day on a map with your travel buddies, keep every reservation in one place, then turn the trip into a journal you will want to reread.",
        "soon_ios": "Coming soon to the App Store", "soon_android": "Coming soon to Google Play",
        "ios": "Download on the App Store (Türkiye)", "android": "Get it on Google Play",
        "web": "Open in your browser", "web_soon": "Web version coming soon",
        "how_h": "One app for the whole trip",
        "how": [("Plan", "Add places, sort them into days and see each day as a route on the map."),
                ("Travel", "The Today view shows what is next. Mark visits as you go, even unplanned ones."),
                ("Remember", "Write the journal, add photos and notes for every place you visited."),
                ("Share", "Invite friends to plan together, chat inside the trip, share stories or a public trip page.")],
        "feat_h": "What you can do",
        "feats": [("Day-by-day itinerary", "Drag places into days, see times and the order of stops."),
                  ("Trip map", "Every place and every day's route on one map."),
                  ("Plan together", "Invite members, edit the same trip and talk in the trip chat."),
                  ("Reservations", "Flights, hotels and tickets saved next to the plan."),
                  ("Journal and stories", "Photos and notes per place, stories to share with followers."),
                  ("Discover", "Browse public trips from other travellers for ideas.")],
        "plus_h": "Mapinjo Plus",
        "plus_lead": "Mapinjo is free to use. Plus is for people who travel a lot or plan big group trips.",
        "free_h": "Free", "plus_name": "Plus",
        "free": ["Planning, itinerary, map, journal and stories", "2 active trips at a time", "100 photos per trip", "Up to 3 members in trips you own", "Joining other people's trips is always free"],
        "plus": ["Unlimited active trips", "Unlimited photos", "Unlimited members in your trips", "Files on reservations (tickets, PDFs)", "Offline access to your trips"],
        "price": "US$4.99 per month or US$29.99 per year. Prices vary by country and are shown in the app before you subscribe. New subscribers get a 7-day free trial. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the period; you can cancel any time in your App Store or Google Play account.",
        "privacy_h": "Your trips stay yours",
        "privacy": "No ads and no selling of your data. Trips are private unless you choose to share them. You can delete your account from inside the app.",
        "legal_h": "Legal", "contact_h": "Contact",
        "legal": [("privacy/", "Privacy Policy", "English"), ("privacy/tr/", "Gizlilik Politikası", "Türkçe"),
                  ("terms/", "Terms of Service", "English"), ("terms/tr/", "Kullanım Koşulları", "Türkçe"),
                  ("support/", "Support", "English"), ("delete-account/", "Delete your account", "English")],
        "contact": "Support and abuse reports: support@mapinjo.com · Privacy requests: privacy@mapinjo.com",
        "footer": "Mapinjo is operated by Ömer Selçok, an individual developer. “Ominova Studio” is a public-facing brand name, not a separate legal entity.",
    },
    "tr": {
        "lang": "tr", "other": "../", "other_label": "English", "base": "../",
        "title": "Mapinjo: seyahati birlikte planla, her anı sakla",
        "desc": "Mapinjo bir seyahat planlayıcısı ve günlüğü. Arkadaşlarınla haritada gün gün planla, rezervasyonları tek yerde tut, geziyi günlüğe ve hikâyelere dönüştür.",
        "tagline": "Planla. Yaşa. Paylaş.",
        "lead": "Seyahat planlayıcısı ve gezi günlüğü tek uygulamada. Yol arkadaşlarınla haritada gün gün planla, tüm rezervasyonları tek yerde tut, sonra geziyi tekrar tekrar okumak isteyeceğin bir günlüğe dönüştür.",
        "soon_ios": "Yakında App Store'da", "soon_android": "Yakında Google Play'de",
        "ios": "App Store'dan indir", "android": "Google Play'den edinin",
        "web": "Tarayıcıda aç", "web_soon": "Web sürümü yakında",
        "how_h": "Gezinin tamamı için tek uygulama",
        "how": [("Planla", "Yerleri ekle, günlere ayır, her günü haritada bir rota olarak gör."),
                ("Yaşa", "Bugün ekranı sıradakini gösterir. Gezdiğin yerleri işaretle, plansız olanları da."),
                ("Hatırla", "Günlüğü yaz, gezdiğin her yere fotoğraf ve not ekle."),
                ("Paylaş", "Arkadaşlarını birlikte planlamaya davet et, gezinin içinde sohbet et, hikâye ya da herkese açık gezi sayfası paylaş.")],
        "feat_h": "Neler yapabilirsin",
        "feats": [("Gün gün plan", "Yerleri günlere sürükle, saatleri ve durak sırasını gör."),
                  ("Gezi haritası", "Tüm yerler ve her günün rotası tek haritada."),
                  ("Birlikte planla", "Üyeleri davet et, aynı geziyi düzenleyin, gezi sohbetinde konuşun."),
                  ("Rezervasyonlar", "Uçak, otel ve biletler planın yanında kayıtlı."),
                  ("Günlük ve hikâyeler", "Her yer için fotoğraf ve notlar, takipçilerinle paylaşacağın hikâyeler."),
                  ("Keşfet", "Fikir almak için diğer gezginlerin herkese açık gezilerine göz at.")],
        "plus_h": "Mapinjo Plus",
        "plus_lead": "Mapinjo'yu ücretsiz kullanabilirsin. Plus, sık seyahat edenler ve kalabalık grup gezisi planlayanlar için.",
        "free_h": "Ücretsiz", "plus_name": "Plus",
        "free": ["Planlama, gün gün plan, harita, günlük ve hikâyeler", "Aynı anda 2 aktif gezi", "Gezi başına 100 fotoğraf", "Sahibi olduğun gezilerde en fazla 3 üye", "Başkalarının gezisine katılmak her zaman ücretsiz"],
        "plus": ["Sınırsız aktif gezi", "Sınırsız fotoğraf", "Gezilerinde sınırsız üye", "Rezervasyonlara dosya ekleme (bilet, PDF)", "Gezilerine çevrimdışı erişim"],
        "price": "Türkiye'de aylık 149,99 TL ya da yıllık 899,99 TL (diğer ülkelerde aylık 4,99 ABD doları ya da yıllık 29,99 ABD doları; fiyatlar ülkeye göre değişir ve abone olmadan önce uygulamada gösterilir). Yeni abonelere 7 gün ücretsiz deneme. Abonelik, dönem bitmeden en az 24 saat önce iptal edilmezse otomatik yenilenir; App Store ya da Google Play hesabından istediğin zaman iptal edebilirsin.",
        "privacy_h": "Gezilerin sana ait",
        "privacy": "Reklam yok, verilerin satılmaz. Paylaşmayı seçmediğin sürece gezilerin gizli kalır. Hesabını uygulamanın içinden silebilirsin.",
        "legal_h": "Hukuki belgeler", "contact_h": "İletişim",
        "legal": [("privacy/tr/", "Gizlilik Politikası", "Türkçe"), ("privacy/", "Privacy Policy", "English"),
                  ("terms/tr/", "Kullanım Koşulları", "Türkçe"), ("terms/", "Terms of Service", "English"),
                  ("support/tr/", "Destek", "Türkçe"), ("delete-account/tr/", "Hesabınızı silin", "Türkçe")],
        "contact": "Destek ve ihlal bildirimleri: support@mapinjo.com · Gizlilik talepleri: privacy@mapinjo.com",
        "footer": "Mapinjo, bireysel geliştirici Ömer Selçok tarafından işletilir. “Ominova Studio” bir marka adıdır, ayrı bir tüzel kişilik değildir.",
    },
}

CSS = """:root{--navy:#0B2D6B;--blue:#1E88FF;--cyan:#4CC3FF;--sky:#8ED8FF;--canvas:#F4F7FB;--ink:#17233B;--muted:#56627A;--line:#E1E7F0;--card:#fff}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--canvas);-webkit-font-smoothing:antialiased}
a{color:var(--blue)}.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.top{display:flex;align-items:center;justify-content:space-between;height:64px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:20px;letter-spacing:.2px}
.brand img{width:34px;height:34px;border-radius:9px}
.lang{color:#fff;opacity:.85;font-size:15px;text-decoration:none;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:4px 12px}
.lang:hover{opacity:1}
.hero{background:radial-gradient(1200px 500px at 80% -10%,rgba(76,195,255,.35),transparent 60%),linear-gradient(160deg,#0B2D6B 0%,#0E3C8C 60%,#1557B8 100%);color:#fff;padding-bottom:72px}
.hero-grid{display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center;padding-top:40px}
.tag{display:inline-block;font-weight:700;letter-spacing:.4px;color:var(--sky);font-size:15px;margin-bottom:12px}
h1{font-size:clamp(34px,5vw,54px);line-height:1.08;margin:0 0 18px;letter-spacing:-.5px}
.lead{font-size:19px;opacity:.92;max-width:560px;margin:0 0 28px}
.ctas{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 18px;border-radius:12px;font-weight:700;font-size:15px;text-decoration:none;border:1px solid rgba(255,255,255,.4);color:#fff;background:rgba(255,255,255,.08)}
.btn.primary{background:#fff;color:var(--navy);border-color:#fff}
.btn.disabled{opacity:.75;cursor:default}
.symbol{justify-self:center;width:min(360px,80%);filter:drop-shadow(0 20px 40px rgba(0,0,0,.25))}
section{padding:64px 0}h2{font-size:clamp(26px,3.2vw,34px);line-height:1.2;margin:0 0 28px;color:var(--navy);letter-spacing:-.3px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;counter-reset:s}
.step{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.step b{display:block;font-size:18px;color:var(--navy);margin-bottom:6px}
.step b::before{counter-increment:s;content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--blue);color:#fff;font-size:14px;margin-right:8px}
.step p,.feat p{margin:0;color:var(--muted);font-size:16px}
.feats{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.feat{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.feat b{display:block;color:var(--ink);margin-bottom:4px}
.plans{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:8px}
.plan{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:24px}
.plan.plus{border:2px solid var(--blue);box-shadow:0 10px 30px rgba(30,136,255,.12)}
.plan h3{margin:0 0 12px;font-size:20px;color:var(--navy)}
.plan ul{margin:0;padding-left:20px}.plan li{margin:6px 0}
.fine{color:var(--muted);font-size:14px;margin-top:16px;max-width:860px}
.band{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.legal{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.legal a{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none;color:var(--ink)}
.legal a:hover{border-color:var(--blue)}.legal span{display:block;color:var(--muted);font-size:13px}
footer{color:var(--muted);font-size:13px;padding:28px 0 40px;text-align:center}
@media (max-width:860px){.hero-grid{grid-template-columns:1fr}.symbol{width:200px;order:-1;justify-self:start}.steps,.feats,.legal{grid-template-columns:1fr 1fr}.plans{grid-template-columns:1fr}}
@media (max-width:520px){.steps,.feats,.legal{grid-template-columns:1fr}section{padding:48px 0}}"""


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cta(t: dict) -> str:
    b = []
    b.append(f'<a class="btn primary" href="{STORE_IOS}">{t["ios"]}</a>' if STORE_IOS else f'<span class="btn primary disabled">{t["soon_ios"]}</span>')
    b.append(f'<a class="btn" href="{STORE_ANDROID}">{t["android"]}</a>' if STORE_ANDROID else f'<span class="btn disabled">{t["soon_android"]}</span>')
    b.append(f'<a class="btn" href="{WEB_APP}">{t["web"]}</a>' if WEB_APP else f'<span class="btn disabled">{t["web_soon"]}</span>')
    return "".join(b)


def page(t: dict) -> str:
    a = t["base"] + "assets/"
    steps = "".join(f'<div class="step"><b>{esc(h)}</b><p>{esc(p)}</p></div>' for h, p in t["how"])
    feats = "".join(f'<div class="feat"><b>{esc(h)}</b><p>{esc(p)}</p></div>' for h, p in t["feats"])
    free = "".join(f"<li>{esc(x)}</li>" for x in t["free"])
    plus = "".join(f"<li>{esc(x)}</li>" for x in t["plus"])
    legal = "".join(f'<a href="{t["base"]}{h}"><strong>{esc(n)}</strong><span>{esc(l)}</span></a>' for h, n, l in t["legal"])
    alt = "tr" if t["lang"] == "en" else "en"
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="apple-itunes-app" content="app-id=6831568303">
<title>{esc(t['title'])}</title>
<meta name="description" content="{esc(t['desc'])}">
<link rel="alternate" hreflang="en" href="https://mapinjo.com/"><link rel="alternate" hreflang="tr" href="https://mapinjo.com/tr/">
<meta property="og:title" content="{esc(t['title'])}"><meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:image" content="https://mapinjo.com/assets/og-image.png"><meta property="og:type" content="website">
<meta name="theme-color" content="#0B2D6B">
<link rel="icon" href="{a}favicon-64.png"><link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<style>{CSS}</style>
</head>
<body>
<header class="hero">
  <div class="wrap top"><a class="brand" href="{t['base'] or './'}"><img src="{a}apple-touch-icon.png" alt="">Mapinjo</a><a class="lang" href="{t['other']}" hreflang="{alt}">{t['other_label']}</a></div>
  <div class="wrap hero-grid">
    <div><span class="tag">{esc(t['tagline'])}</span><h1>{esc(t['title'].split(': ',1)[1][0].upper() + t['title'].split(': ',1)[1][1:])}</h1>
    <p class="lead">{esc(t['lead'])}</p><div class="ctas">{cta(t)}</div></div>
    <img class="symbol" src="{a}mapinjo-symbol.png" alt="">
  </div>
</header>
<main>
<section><div class="wrap"><h2>{esc(t['how_h'])}</h2><div class="steps">{steps}</div></div></section>
<section class="band"><div class="wrap"><h2>{esc(t['feat_h'])}</h2><div class="feats">{feats}</div></div></section>
<section id="plus"><div class="wrap"><h2>{esc(t['plus_h'])}</h2><p>{esc(t['plus_lead'])}</p>
<div class="plans"><div class="plan"><h3>{esc(t['free_h'])}</h3><ul>{free}</ul></div><div class="plan plus"><h3>{esc(t['plus_name'])}</h3><ul>{plus}</ul></div></div>
<p class="fine">{esc(t['price'])}</p></div></section>
<section class="band"><div class="wrap"><h2>{esc(t['privacy_h'])}</h2><p>{esc(t['privacy'])}</p></div></section>
<section><div class="wrap"><h2>{esc(t['legal_h'])}</h2><div class="legal">{legal}</div>
<h2 style="margin-top:40px">{esc(t['contact_h'])}</h2><p>{esc(t['contact'])}</p></div></section>
</main>
<footer><div class="wrap">© 2026 Mapinjo · {esc(t['footer'])}</div></footer>
</body></html>
"""


def main():
    (ROOT / "index.html").write_text(page(T["en"]))
    (ROOT / "tr").mkdir(exist_ok=True)
    (ROOT / "tr" / "index.html").write_text(page(T["tr"]))
    print("ok")


if __name__ == "__main__":
    main()
