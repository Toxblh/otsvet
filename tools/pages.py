#!/usr/bin/env python3
"""Writes index.html (English) and ru/index.html (Russian) from one template, so that the two say the same.
The site itself is plain HTML and CSS: GitHub Pages serves the files as they are. Run: python3 tools/pages.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GH = "https://github.com/Toxblh"
VERSION = "v1.2.0"
DL = {
    "linux": f"{GH}/otsvet-linux/releases/download/{VERSION}/otsvet-linux-{VERSION}-x86_64.tar.gz",
    "full": f"{GH}/otsvet-android/releases/download/{VERSION}/otsvet-full-{VERSION}.apk",
    "store": f"{GH}/otsvet-android/releases/download/{VERSION}/otsvet-store-{VERSION}.apk",
}

PHONE_ICON = '<svg viewBox="0 0 16 16" fill="currentColor"><path d="M3.6 1.2c.4-.3 1-.3 1.3.1l1.8 2.3c.3.4.3.9 0 1.3l-.9 1.1a9.6 9.6 0 0 0 4.2 4.2l1.1-.9c.4-.3.9-.3 1.3 0l2.3 1.8c.4.3.4.9.1 1.3l-1 1.2c-.6.7-1.6 1-2.5.7A13.4 13.4 0 0 1 2 5.1c-.3-.9 0-1.9.7-2.5z"/></svg>'

T = {
    "en": {
        "lang": "en", "other": "ru/", "other_label": "Русский", "root": "",
        "title": "Otsvet — your phone's calls on your Linux desktop",
        "desc": "Otsvet puts an Android phone on its person's Linux computer: calls first — ring, answer, dial, contacts, the voice over Bluetooth.",
        "nav": ["Features", "Screenshots", "How it works", "Install"],
        "badge": "Call · 0:42",
        "h1": "Your phone's calls, <em>right on your Linux desktop</em>",
        "lead": "Otsvet is a companion for your Android phone, in the spirit of KDE Connect. Its first job is calls: see who rings, answer, dial from your contacts and talk through the computer's speakers and microphone.",
        "b_linux": "Linux app", "b_android": "Android app", "b_how": "How it works",
        "f_h": "What it does", "f_sub": "Everything below exists and works today. Otsvet is young (0.1): it is built in the open and tested on real phones.",
        "features": [
            ("📞", "A call window of its own", "GTK 4 and libadwaita: who (avatar and name), how long, mute, a keypad for tones, hang up. Answer or decline when it rings."),
            ("🔢", "Dialer, contacts, recent calls", "Type a number on the keypad or search your contacts; recent calls are one click away. The name of a typed number is shown as you type."),
            ("🎧", "The voice over Bluetooth", "The computer becomes the phone's hands-free (HFP) through PipeWire's own telephony or oFono, as a car would. Otsvet pairs Bluetooth for you."),
            ("🌊", "Both voices, live", "A wave in the window: the other side on the left, you on the right; grey when you are muted."),
            ("🟢", "A call pill in the top bar", "GNOME: a green pill with a handset and the time, as on Android; the call pinned first in the notification list, with mute and hang up."),
            ("📌", "Always on top", "GNOME: the call window stays above every window and on every workspace."),
            ("🔗", "tel: links", "Click a phone number on a website and Otsvet opens with it typed in, Flatpak browsers included."),
            ("⌨️", "otsvetctl", "Everything from the terminal: phones, pairing, calls, dial, tones, mute, contacts, the voice check."),
        ],
        "s_h": "Screenshots", "s_sub": "The call window follows the system: light or dark, English, Russian or Ukrainian.",
        "shots": [
            ("call", "A call: who, how long, both voices, mute, keypad, hang up."),
            ("ringing", "Ringing: answer or decline."),
            ("keypad", "The dialer: a number typed, its contact found."),
            ("dialer", "Contacts and recent calls."),
            ("dialing", "Dialling, with the keypad open for menus."),
            ("muted", "Muted: what you say does not leave, and the wave says so."),
        ],
        "a_h": "On the phone", "a_sub": "The Android app is the phone's side: it tells the computer about calls and does what it asks.",
        "a_points": [
            "Pairing with a computer by a code shown on the phone; TLS only, the certificate pinned.",
            "For each computer you choose: nothing, a notification about calls, or the calls themselves.",
            "“Show who is calling” is yours to switch: off, a call is only “a call”.",
            "Pairs Bluetooth with the computer for the voice, from one button.",
        ],
        "v_h": "Two Android variants",
        "v_cols": ["", "Store", "Full"],
        "v_rows": [
            ("Calls: ring, answer, decline, dial, tones, mute", "yes", "yes"),
            ("The voice over Bluetooth", "yes", "yes"),
            ("Caller's name and recent calls from the phone", "no:asks for no contacts or call log permission (store rules)", "yes"),
            ("Voice over Wi-Fi through Shizuku", "no:—", "exp:experimental"),
        ],
        "v_note": "Voice over Wi-Fi needs <a href=\"https://shizuku.rikka.app/\">Shizuku</a> and a phone whose modem lets the call's audio be taken (Android 13+). It is experimental and off by default; Bluetooth stays the way the voice goes.",
        "h_h": "How it works",
        "h_sub": "Two ends: the phone (a server) and the computer (<code>otsvetd</code>, a client). No cloud, no account: the two talk directly on your network.",
        "h_steps": [
            "The phone announces itself on the local network (mDNS <code>_otsvet._tcp</code>); <code>otsvetd</code> finds it, or takes its address typed by hand.",
            "You pair once: the phone shows a six-digit code, you type it on the computer. Both pin each other's certificate; everything after is TLS.",
            "On the phone you choose what this computer gets. In “calls”, <code>otsvetd</code> hears every call, answers and dials, and keeps a copy of your contacts and recent calls for the dialer.",
            "The voice goes over Bluetooth: the computer is the phone's hands-free, the sound plays and records through PipeWire.",
            "The call window, the GNOME extension and <code>otsvetctl</code> talk to <code>otsvetd</code> on D-Bus (<code>dev.otsvet.Otsvet1</code>).",
        ],
        "p_h": "Privacy",
        "p": [
            "Numbers and names travel only on a paired TLS connection, and never go into a log or an error report: a call is logged by its id and state, a number by its count of digits.",
            "The copy of your contacts is yours: <code>~/.local/share/otsvet/contacts/</code>, readable only by you (mode 0600), deleted when the phone is forgotten.",
            "Only anonymous error reports leave your network: what failed and where, the app and system versions, scrubbed of numbers, names and addresses. Switch them off on the phone’s main screen or with <code>otsvetctl reports off</code>. Free software under GPL-3.0-or-later.",
        ],
        "i_h": "Install", "i_sub": "Version 1.2.0: ready programs for Linux (x86_64) and APKs for Android. Or build from source.",
        "dl_linux": "Download for Linux", "dl_full": "APK, full (with Shizuku)", "dl_store": "APK, store", "dl_all": "All releases", "dl_src": "From source:",
        "i_linux": "Linux", "i_android": "Android",
        "i_linux_req": "Needs Rust, GStreamer, GTK 4.14+, libadwaita 1.6+ (their -devel packages), BlueZ and PipeWire 1.4+ with its hands-free (or oFono). GNOME Shell 46–51 for the extension.",
        "i_android_req": "Android 8.0 or newer. Open Otsvet, allow what it asks, switch on “Available to computers”.",
        "i_after": "Then open Otsvet on the computer: its setup window pairs the phone by the code it shows, sets up Bluetooth and checks the voice. Log out and in once for the GNOME extension.",
        "foot": "Otsvet — GPL-3.0-or-later.",
    },
    "ru": {
        "lang": "ru", "other": "../", "other_label": "English", "root": "../",
        "title": "Отсвет — звонки телефона на рабочем столе Linux",
        "desc": "Отсвет переносит Android-телефон на компьютер с Linux: сначала звонки — входящие, ответ, набор, контакты, голос по Bluetooth.",
        "nav": ["Возможности", "Скриншоты", "Как устроено", "Установка"],
        "badge": "Разговор · 0:42",
        "h1": "Звонки телефона <em>прямо на рабочем столе Linux</em>",
        "lead": "Отсвет — компаньон для Android-телефона в духе KDE Connect. Первое, что он умеет, — звонки: видно, кто звонит, можно ответить, набрать номер из контактов и говорить через динамики и микрофон компьютера.",
        "b_linux": "Для Linux", "b_android": "Для Android", "b_how": "Как устроено",
        "f_h": "Что умеет", "f_sub": "Всё ниже уже есть и работает. Отсвет молодой (0.1): он делается открыто и проверяется на настоящих телефонах.",
        "features": [
            ("📞", "Своё окно звонка", "GTK 4 и libadwaita: кто (аватар и имя), сколько идёт разговор, микрофон, клавиатура для тонов, завершить. Ответить или отклонить входящий."),
            ("🔢", "Набор, контакты, недавние", "Номер набирается на клавиатуре или находится поиском по контактам; недавние вызовы в один клик. Имя набранного номера видно сразу."),
            ("🎧", "Голос по Bluetooth", "Компьютер становится гарнитурой телефона (HFP) через телефонию PipeWire или oFono, как в машине. Отсвет сам сопрягает Bluetooth."),
            ("🌊", "Оба голоса вживую", "Волна в окне: собеседник слева, вы справа; серая, когда микрофон выключен."),
            ("🟢", "Пилюля звонка в панели", "GNOME: зелёная пилюля с трубкой и временем, как в Android; звонок закреплён первым в списке уведомлений, с микрофоном и завершением."),
            ("📌", "Всегда поверх", "GNOME: окно звонка над всеми окнами и на всех рабочих столах."),
            ("🔗", "Ссылки tel:", "Нажмите номер на сайте — Отсвет откроется с ним, в том числе из браузеров Flatpak."),
            ("⌨️", "otsvetctl", "Всё из терминала: телефоны, сопряжение, звонки, набор, тоны, микрофон, контакты, проверка голоса."),
        ],
        "s_h": "Скриншоты", "s_sub": "Окно звонка следует за системой: светлая или тёмная тема, русский, английский или украинский.",
        "shots": [
            ("call", "Разговор: кто, сколько, оба голоса, микрофон, клавиатура, завершить."),
            ("ringing", "Входящий: ответить или отклонить."),
            ("keypad", "Набор: номер введён, контакт найден."),
            ("dialer", "Контакты и недавние вызовы."),
            ("dialing", "Вызов, клавиатура открыта для голосового меню."),
            ("muted", "Микрофон выключен: ничего не уходит, и волна это показывает."),
        ],
        "a_h": "На телефоне", "a_sub": "Приложение для Android — сторона телефона: рассказывает компьютеру о звонках и делает то, что он просит.",
        "a_points": [
            "Сопряжение с компьютером по коду на экране телефона; только TLS, сертификат закреплён.",
            "Для каждого компьютера вы выбираете: ничего, уведомление о звонках или сами звонки.",
            "«Показывать, кто звонит» включаете вы: выключено — звонок просто «звонок».",
            "Сопрягает Bluetooth с компьютером для голоса одной кнопкой.",
        ],
        "v_h": "Два варианта для Android",
        "v_cols": ["", "Store", "Полный"],
        "v_rows": [
            ("Звонки: входящие, ответ, отклонить, набор, тоны, микрофон", "yes", "yes"),
            ("Голос по Bluetooth", "yes", "yes"),
            ("Имя звонящего и недавние вызовы с телефона", "no:не просит доступ к контактам и журналу (правила магазина)", "yes"),
            ("Голос по Wi-Fi через Shizuku", "no:—", "exp:экспериментально"),
        ],
        "v_note": "Голосу по Wi-Fi нужен <a href=\"https://shizuku.rikka.app/\">Shizuku</a> и телефон, модем которого отдаёт звук звонка (Android 13+). Это эксперимент, по умолчанию выключен; основной путь голоса — Bluetooth.",
        "h_h": "Как устроено",
        "h_sub": "Две стороны: телефон (сервер) и компьютер (<code>otsvetd</code>, клиент). Без облака и учётных записей: они говорят напрямую в вашей сети.",
        "h_steps": [
            "Телефон объявляет себя в локальной сети (mDNS <code>_otsvet._tcp</code>); <code>otsvetd</code> находит его или берёт адрес, введённый вручную.",
            "Сопряжение один раз: телефон показывает шесть цифр, вы вводите их на компьютере. Стороны закрепляют сертификаты друг друга; дальше всё по TLS.",
            "На телефоне вы выбираете, что получает этот компьютер. В режиме «звонки» <code>otsvetd</code> слышит каждый звонок, отвечает и набирает и хранит копию контактов и недавних вызовов для набора.",
            "Голос идёт по Bluetooth: компьютер — гарнитура телефона, звук играет и пишется через PipeWire.",
            "Окно звонка, расширение GNOME и <code>otsvetctl</code> говорят с <code>otsvetd</code> по D-Bus (<code>dev.otsvet.Otsvet1</code>).",
        ],
        "p_h": "Приватность",
        "p": [
            "Номера и имена передаются только по сопряжённому TLS-соединению и никогда не попадают в журналы, отчёты о сбоях и счётчики: звонок пишется по его id и состоянию, номер — числом цифр.",
            "Копия контактов — ваша: <code>~/.local/share/otsvet/contacts/</code>, читать может только вы (права 0600), удаляется, когда телефон забыт.",
            "Из вашей сети уходят только анонимные отчёты об ошибках: что и где сломалось, версии приложения и системы — без номеров, имён и адресов. Выключаются на главном экране телефона или командой <code>otsvetctl reports off</code>. Свободное ПО под GPL-3.0-or-later.",
        ],
        "i_h": "Установка", "i_sub": "Версия 1.2.0: готовые программы для Linux (x86_64) и APK для Android. Или сборка из исходников.",
        "dl_linux": "Скачать для Linux", "dl_full": "APK, полный (с Shizuku)", "dl_store": "APK, для магазинов", "dl_all": "Все релизы", "dl_src": "Из исходников:",
        "i_linux": "Linux", "i_android": "Android",
        "i_linux_req": "Нужны Rust, GStreamer, GTK 4.14+, libadwaita 1.6+ (их -devel-пакеты), BlueZ и PipeWire 1.4+ с его гарнитурой (или oFono). Для расширения — GNOME Shell 46–51.",
        "i_android_req": "Android 8.0 и новее. Откройте Отсвет, разрешите то, что он просит, включите «Доступен компьютерам».",
        "i_after": "Потом откройте Отсвет на компьютере: окно настройки свяжет его с телефоном по коду, сопряжёт Bluetooth и проверит голос. Для расширения GNOME один раз выйдите из сеанса и войдите снова.",
        "foot": "Отсвет — GPL-3.0-or-later.",
    },
}


def pic(root, lang, name, alt, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source srcset="{root}img/{lang}-{name}-dark.png?v=2" media="(prefers-color-scheme: dark)">'
            f'<img{c} src="{root}img/{lang}-{name}-light.png?v=2" alt="{alt}" loading="lazy"></picture>')


def page(t):
    r, l = t["root"], t["lang"]
    ids = ["features", "screenshots", "how", "install"]
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    feats = "".join(f'<div class="card"><div class="ic">{ic}</div><h3>{h}</h3><p>{p}</p></div>'
                    for ic, h, p in t["features"])
    shots = "".join(f'<figure>{pic(r, l, n, c)}<figcaption>{c}</figcaption></figure>' for n, c in t["shots"])
    points = "".join(f"<li>{p}</li>" for p in t["a_points"])

    def cell(v):
        if v == "yes":
            return '<td class="yes">✓</td>'
        kind, _, text = v.partition(":")
        if kind == "exp":
            return f'<td class="yes">✓ <span class="tag">{text}</span></td>'
        return f'<td class="no">{text}</td>'
    rows = "".join(f"<tr><td>{a}</td>{cell(b)}{cell(c)}</tr>" for a, b, c in t["v_rows"])
    head = "".join(f"<th>{c}</th>" for c in t["v_cols"])
    steps = "".join(f"<li>{s}</li>" for s in t["h_steps"])
    priv = "".join(f'<div class="card"><p>{p}</p></div>' for p in t["p"])
    return f"""<!DOCTYPE html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="https://toxblh.github.io/otsvet/img/{l}-call-dark.png">
<link rel="alternate" hreflang="en" href="https://toxblh.github.io/otsvet/">
<link rel="alternate" hreflang="ru" href="https://toxblh.github.io/otsvet/ru/">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{r}{'' if l == 'en' else 'ru/'}"><span class="logo">{PHONE_ICON}</span>{'Otsvet' if l == 'en' else 'Отсвет'}</a>
  <nav class="links">{nav}<a class="lang" href="{t["other"]}">{t["other_label"]}</a></nav>
</div></header>

<main class="wrap">
<section class="hero">
  <div>
    <span class="pill-badge">{PHONE_ICON}{t["badge"]}</span>
    <h1>{t["h1"]}</h1>
    <p class="lead">{t["lead"]}</p>
    <div class="buttons">
      <a class="btn primary" href="{GH}/otsvet-linux">{t["b_linux"]}</a>
      <a class="btn" href="{GH}/otsvet-android">{t["b_android"]}</a>
      <a class="btn" href="#how">{t["b_how"]}</a>
    </div>
  </div>
  <div class="stack">
    {pic(r, l, "dialer", t["shots"][3][1], "shot back")}
    {pic(r, l, "call", t["shots"][0][1], "shot front")}
  </div>
</section>

<section id="features">
  <h2>{t["f_h"]}</h2>
  <p class="sub">{t["f_sub"]}</p>
  <div class="grid">{feats}</div>
</section>

<section id="screenshots">
  <h2>{t["s_h"]}</h2>
  <p class="sub">{t["s_sub"]}</p>
  <div class="gallery">{shots}</div>
</section>

<section id="android">
  <div class="split">
    <div>
      <h2>{t["a_h"]}</h2>
      <p class="sub">{t["a_sub"]}</p>
      <ul>{points}</ul>
      <h3>{t["v_h"]}</h3>
      <table><tr>{head}</tr>{rows}</table>
      <p class="note">{t["v_note"]}</p>
    </div>
    <img class="phone-shot" src="{r}img/android-main.png" alt="{t["a_h"]}" loading="lazy">
  </div>
</section>

<section id="how">
  <h2>{t["h_h"]}</h2>
  <p class="sub">{t["h_sub"]}</p>
  <ol class="steps">{steps}</ol>
</section>

<section id="privacy">
  <h2>{t["p_h"]}</h2>
  <div class="grid">{priv}</div>
</section>

<section id="install">
  <h2>{t["i_h"]}</h2>
  <p class="sub">{t["i_sub"]}</p>
  <div class="split">
    <div>
      <h3>{t["i_linux"]}</h3>
      <p>{t["i_linux_req"]}</p>
      <p class="cta"><a class="btn primary" href="{DL["linux"]}">{t["dl_linux"]}</a> <a class="btn" href="{GH}/otsvet-linux/releases">{t["dl_all"]}</a></p>
      <p>{t["dl_src"]}</p>
<pre><code>tar xf otsvet-linux-{VERSION}-x86_64.tar.gz
cd otsvet-linux-{VERSION}-x86_64 && ./install.sh</code></pre>
<pre><code>git clone {GH}/otsvet-linux
cd otsvet-linux
./install.sh</code></pre>
    </div>
    <div>
      <h3>{t["i_android"]}</h3>
      <p>{t["i_android_req"]}</p>
      <p class="cta"><a class="btn primary" href="{DL["full"]}">{t["dl_full"]}</a> <a class="btn" href="{DL["store"]}">{t["dl_store"]}</a> <a class="btn" href="{GH}/otsvet-android/releases">{t["dl_all"]}</a></p>
      <p>{t["dl_src"]}</p>
<pre><code>git clone {GH}/otsvet-android
cd otsvet-android
./gradlew assembleFullDebug</code></pre>
    </div>
  </div>
  <p class="note">{t["i_after"]}</p>
</section>
</main>

<footer><div class="wrap">
  <span>{t["foot"]}</span>
  <span><a href="{GH}/otsvet-linux">otsvet-linux</a> · <a href="{GH}/otsvet-android">otsvet-android</a> · <a href="{GH}/otsvet-linux/blob/main/PROTOCOL.md">PROTOCOL.md</a></span>
</div></footer>
</body>
</html>
"""


(ROOT / "index.html").write_text(page(T["en"]))
(ROOT / "ru").mkdir(exist_ok=True)
(ROOT / "ru" / "index.html").write_text(page(T["ru"]))
