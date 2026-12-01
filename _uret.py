# Siteyi üretir: python3 site/_uret.py  → index.html (Türkçe), en/index.html, destek.html
# App Store bağlantısı belli olunca aşağıdaki APP_STORE değerine yazıp yeniden çalıştırın.
import os
APP_STORE = ""          # örn. "https://apps.apple.com/app/id0000000000"
MAIL = "ghhz.info@gmail.com"
here = os.path.dirname(os.path.abspath(__file__))

T = {
 "tr": dict(lang="tr", root="", other=("English", "en/"), title="Ezan Vakti — Reklamsız namaz vakitleri, kıble ve zikirmatik",
  desc="Tamamen ücretsiz namaz vakitleri uygulaması. Reklam yok, abonelik yok, hesap yok. Diyanet vakitleri, kıble pusulası, zikirmatik, sadaka kumbarası ve widget'lar.",
  nav=("Özellikler", "Gizlilik", "Destek"),
  h1="Namaz vakitleri. <em>Başka hiçbir şey.</em>", lead="Reklam yok, abonelik yok, hesap yok. Günün vakitleri tek bakışta, sade ve sakin bir ekranda.",
  cta="App Store'dan indir", soon="Yakında App Store'da", free="iPhone için · Tamamen ücretsiz",
  promise=[("Reklam", "yok", "Ekranda yalnızca vakitler var."), ("Abonelik", "yok", "Bütün özellikler ücretsiz."), ("Hesap", "yok", "Kayıt olmadan açıp kullanın."), ("İzleme", "yok", "Uygulama veri toplamaz.")],
  feats=[("vakitler", "Günün vakitleri tek bakışta", "Güneş yayı, günün bütün vakitlerini ve bir sonraki vakte kalan süreyi tek ekranda gösterir.", ["Türkiye'de ve dünyada ilçenize göre Diyanet takvimi", "İnternet yokken vakitler cihazda hesaplanır", "Haftalık tablo ve yalnızca seçtiğiniz vakitlerde bildirim"]),
         ("koyu", "Gece de göz yormaz", "Koyu temada gökyüzü günün saatine göre değişir: seher, gündüz, gün batımı ve gece. Açık tema sıcak kum tonlarındadır.", []),
         ("kible", "Kıble pusulası", "Telefonu çevirin, yön kendini göstersin. Konum izni vermek istemezseniz şehrinizi listeden seçersiniz.", []),
         ("zikirmatik", "Zikirmatik", "Hazır zikirler, kendi zikriniz, hedef ve tur sayacı. Bugün kaç zikir çektiğinizi de görürsünüz.", []),
         ("sadaka", "Sadaka kumbarası", "Niyet ettiğiniz sadakaları not edin. Sanal bir kumbaradır: uygulama içinden ödeme yapılmaz, kart bilgisi istenmez.", []),
         ("dini_gunler", "Dini günler", "Kandiller, Ramazan ve bayramlar, kalan gün sayısıyla.", [])],
  more_h="Telefonu açmadan", more_sub="Vakitler ana ekranda, kilit ekranında ve bileğinizde.",
  more=[("widget.jpg", "", "Ana ekran araçları", "Küçük, orta ve büyük boy; uygulamanın temasını izler."), ("kilit_ekrani_tr.jpg", "", "Kilit ekranı", "Bir sonraki vakte kalan süre, telefonu açmadan."), ("saat_tr.jpg", "watch", "Apple Watch", "Vakitler ve geri sayım bileğinizde.")],
  priv_h="Verileriniz sizde kalır", priv=["Ezan Vakti sizden veri toplamaz. Hesap açmanız gerekmez; reklam ve izleme yazılımı yoktur.", "Konumunuz yalnızca bulunduğunuz ilçeyi ve kıble yönünü bulmak için kullanılır ve telefonunuzdan çıkmaz. Seçtiğiniz konum, zikir sayıları ve sadaka kayıtları yalnızca cihazınızda tutulur."],
  priv_link="Gizlilik politikasının tamamı", rights="Vakitler Diyanet İşleri Başkanlığı takvimine dayanır. Uygulama Diyanet ile bağlantılı değildir.",
  alts=dict(vakitler="Vakitler ekranı: güneş yayı ve haftalık tablo", koyu="Koyu temada Vakitler ekranı", kible="Kıble pusulası ekranı", zikirmatik="Zikirmatik ekranı", sadaka="Sadaka kumbarası ekranı", dini_gunler="Dini günler listesi")),
 "en": dict(lang="en", root="../", other=("Türkçe", "../"), title="Ezan Vakti — Ad-free prayer times, qibla and dhikr",
  desc="A completely free prayer times app. No ads, no subscriptions, no account. Diyanet prayer times, qibla compass, dhikr counter, charity jar and widgets.",
  nav=("Features", "Privacy", "Support"),
  h1="Prayer times. <em>Nothing else.</em>", lead="No ads, no subscriptions, no account. Today's prayer times at a glance, on a calm and simple screen.",
  cta="Download on the App Store", soon="Coming soon to the App Store", free="For iPhone · Completely free",
  promise=[("No", "ads", "Only the prayer times on screen."), ("No", "subscriptions", "Every feature is free."), ("No", "account", "Open it and use it, no sign-up."), ("No", "tracking", "The app collects no data.")],
  feats=[("vakitler", "Today's prayer times at a glance", "The sun arc shows all of today's prayer times and the time left until the next one on a single screen.", ["Diyanet timetable for your district, in Türkiye and worldwide", "Times are calculated on the device when you are offline", "Weekly table, and notifications only for the prayers you choose"]),
         ("koyu", "Easy on the eyes at night", "In the dark theme the sky changes with the time of day: dawn, daylight, sunset and night. The light theme uses warm sand tones.", []),
         ("kible", "Qibla compass", "Turn your phone and the direction shows itself. If you would rather not share your location, pick your city from a list.", []),
         ("zikirmatik", "Dhikr counter", "Presets, your own dhikr, targets and rounds, with a running total for today.", []),
         ("sadaka", "Charity jar", "Note the sadaqah you intend to give. It is a virtual jar: the app takes no payments and asks for no card details.", []),
         ("dini_gunler", "Religious days", "Holy nights, Ramadan and Eids, with a countdown.", [])],
  more_h="Without unlocking your phone", more_sub="Prayer times on your Home Screen, Lock Screen and wrist.",
  more=[("widget.jpg", "", "Home Screen widgets", "Small, medium and large; they follow the app's theme."), ("kilit_ekrani_en.jpg", "", "Lock Screen", "Time left until the next prayer, without unlocking."), ("saat_en.jpg", "watch", "Apple Watch", "Prayer times and the countdown on your wrist.")],
  priv_h="Your data stays with you", priv=["Ezan Vakti collects no data. No account is needed, and there are no ads or tracking software.", "Your location is used only to find your district and the qibla direction, and it never leaves your phone. Your chosen location, dhikr counts and charity-jar entries are kept on your device only."],
  priv_link="Read the full privacy policy", rights="Prayer times are based on the Diyanet (Presidency of Religious Affairs of Türkiye) timetable. The app is not affiliated with Diyanet.",
  alts=dict(vakitler="Prayer times screen with the sun arc and weekly table", koyu="Prayer times screen in the dark theme", kible="Qibla compass screen", zikirmatik="Dhikr counter screen", sadaka="Charity jar screen", dini_gunler="List of religious days")),
}

def page(t):
    r = t["root"]
    btn = (f'<a class="btn" href="{APP_STORE}">{t["cta"]}</a>' if APP_STORE
           else f'<span class="btn" aria-disabled="true">{t["soon"]}</span>')
    promise = "".join(
        (f'<li>{a} <b>{b}</b><span>{c}</span></li>' if t["lang"] == "tr" else f'<li><b>{a}</b> {b}<span>{c}</span></li>')
        for a, b, c in t["promise"])
    feats = ""
    for key, h, p, items in t["feats"]:
        ul = "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>" if items else ""
        feats += f'''<div class="feature"><div class="shot"><img class="phone" loading="lazy" src="{r}img/{key}_{t["lang"]}.jpg" alt="{t["alts"][key]}" width="330" height="717"></div><div><h3>{h}</h3><p>{p}</p>{ul}</div></div>\n'''
    more = "".join(f'<div class="card"><img class="{c}" loading="lazy" src="{r}img/{f}" alt=""><h3>{h}</h3><p>{p}</p></div>' for f, c, h, p in t["more"])
    priv = "".join(f"<p>{p}</p>" for p in t["priv"])
    n = t["nav"]
    return f'''<!doctype html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{r}img/og.jpg">
<meta name="color-scheme" content="light dark">
<link rel="icon" href="{r}img/icon.png">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<div class="wrap">
<header class="top">
  <a class="brand" href="{r or "./"}"><img src="{r}img/icon.png" alt="" width="40" height="40">Ezan Vakti</a>
  <nav><a href="#ozellikler">{n[0]}</a><a href="{r}gizlilik.html">{n[1]}</a><a href="{r}destek.html">{n[2]}</a><a href="{t["other"][1]}" hreflang="{"en" if t["lang"] == "tr" else "tr"}">{t["other"][0]}</a></nav>
</header>
<main>
<div class="hero">
  <div>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    {btn}
    <span class="note">{t["free"]}</span>
  </div>
  <img class="phone" src="{r}img/vakitler_{t["lang"]}.jpg" alt="{t["alts"]["vakitler"]}" width="330" height="717">
</div>
<ul class="promise">{promise}</ul>
<section id="ozellikler">
{feats}</section>
<section>
  <h2>{t["more_h"]}</h2>
  <p class="sub">{t["more_sub"]}</p>
  <div class="grid">{more}</div>
</section>
<section>
  <div class="privacy">
    <h2>{t["priv_h"]}</h2>
    {priv}
    <p><a href="{r}gizlilik.html">{t["priv_link"]}</a></p>
  </div>
</section>
</main>
<footer>
  <div><a href="{r}gizlilik.html">{n[1]}</a><a href="{r}destek.html">{n[2]}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
  <div>{t["rights"]}</div>
</footer>
</div>
</body>
</html>
'''

open(os.path.join(here, "index.html"), "w").write(page(T["tr"]))
os.makedirs(os.path.join(here, "en"), exist_ok=True)
open(os.path.join(here, "en", "index.html"), "w").write(page(T["en"]))

def simple(title, body, lang="tr"):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Ezan Vakti</title>
<meta name="color-scheme" content="light dark">
<link rel="icon" href="img/icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="wrap">
<header class="top">
  <a class="brand" href="./"><img src="img/icon.png" alt="" width="40" height="40">Ezan Vakti</a>
  <nav><a href="./">Ana sayfa</a><a href="gizlilik.html">Gizlilik</a><a href="destek.html">Destek</a></nav>
</header>
<main class="page">
{body}
</main>
<footer><div><a href="./">Ezan Vakti</a><a href="mailto:{MAIL}">{MAIL}</a></div></footer>
</div>
</body>
</html>
'''

destek = f'''<h1>Destek</h1>
<p>Sorularınız, önerileriniz ve karşılaştığınız sorunlar için bize yazın: <a href="mailto:{MAIL}">{MAIL}</a>. Uygulamada Ayarlar &gt; Geri bildirim de aynı adrese yeni bir e-posta açar.</p>
<h2>Sık sorulanlar</h2>
<h3>Vakitler nereden geliyor?</h3>
<p>Seçtiğiniz ilçe için Diyanet İşleri Başkanlığı takviminden. İnternet yokken vakitler cihazda hesaplanır ve Diyanet takviminden birkaç dakika farklı olabilir.</p>
<h3>Bildirim gelmiyor.</h3>
<p>iPhone'da Ayarlar &gt; Bildirimler &gt; Ezan Vakti altında bildirimlere izin verildiğinden, uygulamada Ayarlar &gt; Bildirimler altında ilgili vaktin açık olduğundan emin olun. Odak ya da Rahatsız Etme modu bildirimleri susturabilir.</p>
<h3>Widget "Uygulamayı bir kez açın" diyor.</h3>
<p>Uygulamayı açıp birkaç saniye bekleyin; widget yaklaşık yarım dakika içinde güncellenir. Uygulama iki haftadan uzun süre açılmazsa widget verisi eskir.</p>
<h3>Kıble yönü yanlış görünüyor.</h3>
<p>Telefonu metal eşyalardan ve mıknatıslı kılıflardan uzaklaştırıp sekiz çizerek pusulayı ayarlayın. Konum izni verilmediyse yön şehir merkezine göre hesaplanır.</p>
<h3>Sadaka bölümünden ödeme yapılıyor mu?</h3>
<p>Hayır. Sanal bir kumbaradır; yalnızca niyet ettiğiniz tutarı not etmenize yarar. Uygulama ödeme almaz ve kart bilgisi istemez.</p>
<h3>Uygulama ücretli mi?</h3>
<p>Hayır. Reklam, abonelik ve uygulama içi satın alma yoktur.</p>
<hr>
<h2>Support</h2>
<p>For questions, suggestions or problems, write to <a href="mailto:{MAIL}">{MAIL}</a>. In the app, Settings &gt; Feedback opens a new email to the same address.</p>
<p><strong>Where do the prayer times come from?</strong> From the Diyanet (Presidency of Religious Affairs of Türkiye) timetable for the district you select. Offline, times are calculated on the device and may differ by a few minutes.</p>
<p><strong>No notifications?</strong> Check iPhone Settings &gt; Notifications &gt; Ezan Vakti, and in the app Settings &gt; Notifications that the prayer is switched on. Focus modes can silence notifications.</p>
<p><strong>The widget says "Open the app once".</strong> Open the app and wait a few seconds; the widget refreshes within about half a minute.</p>
<p><strong>Does the charity jar take payments?</strong> No. It is a virtual jar for noting amounts you intend to give.</p>
'''
open(os.path.join(here, "destek.html"), "w").write(simple("Destek", destek))
print("üretildi: index.html, en/index.html, destek.html")
