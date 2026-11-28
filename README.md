# Capybara Squad – Projektdokumentation

> Stand: **29.11.2026**, Live-Version **V735** (playcapybarasquad.com und capybarasquad.ru)
> Projektname intern früher «Tarnturm», dann «Splat Squad», seit 03.11.2026 **«Capybara Squad»**.
> Verantwortlich: Martin Kohlhauser. Entwickelt mit Claude (Projekt «Capybarasquad» auf claude.ai).

Capybara Squad ist ein Handyspiel: fallende Blöcke (Puzzle) und Tower Defense in einem. Capybaras verteidigen ihr Feld gegen lustige Monster, die im Außenring laufen. Man baut aus den Blöcken Türme, stellt Waffen darauf und plättet Monster mit Steinen. Die Reise geht in 150 Wellen über 5 Kontinente.

---

## Inhalt
1. [Stand](#1-stand)
2. [Plattformen und Links](#2-plattformen-und-links)
3. [Projektstruktur (Repo)](#3-projektstruktur-repo)
4. [Die Teile des Systems](#4-die-teile-des-systems)
5. [Feste Regeln](#5-feste-regeln)
6. [Spielregeln kurz](#6-spielregeln-kurz)
7. [Entscheidungen (Chronik)](#7-entscheidungen-chronik)
8. [Arbeitsweise: Patch, Deploy, Test](#8-arbeitsweise-patch-deploy-test)
9. [Gedächtnis des Projekts](#9-gedächtnis-des-projekts)
10. [Offene Punkte](#10-offene-punkte)

---

## 1. Stand

| Bereich | Stand 29.11.2026 |
|---|---|
| Spiel (Web) | **V735** live auf .com und .ru, 150 Wellen + 4 Nuts-Abstecher mit je 30 Leveln, spielbar bis zum Finale |
| Sprachen | Englisch (Quelle), Russisch, Spanisch, Portugiesisch (BR); Deutsch abgeschaltet seit V482 |
| Google Play | `com.playcapybarasquad.app` (TWA, AAB 1.0.1), geschlossener Test «Alpha», Tester-Liste «Nov26» (28) |
| RuStore | `ru.capybarasquad.game`, «Capybara Squad: блоки и башни», Version 1.0.0 eingereicht (Konto Lena, физлицо) |
| Server | Hetzner (Nürnberg, CX23): Caddy, capy-api, splatmcp · RU-Spiegel bei Timeweb (Nowosibirsk) |
| Käufe/Werbung | keine; Billing geplant (siehe offene Punkte) |
| Commits | ~790, erster am 03.11.2026 |

**Zuletzt fertig**
- **V735** – PC-Ansicht im Handy-Rahmen: PC mit Maus im Querformat (ab 700 px) wird auf `/desk.html` umgeleitet, Spiel läuft dort als 412×800 skaliert auf Fensterhöhe. Alte Ansicht: `?full=1`.
- **V734** – PC-Bedienung: Shop/Tasche/Zzz lösen beim Drücken aus, Leertaste/Enter drückt den Hauptknopf im Fenster, Boss-Hack 6:6 wird immer wiederholt.
- **V733** – Tutorial-Lektion 2 «YOUR CONTROLS» (jetzt 11 Lektionen).
- **V732** – «LEVEL 3 PACK» im Turm-Menü (ab W31).
- **V731** – Nuts nach dem Finale spielbar (Solo-Abstecher über die Weltkarte).
- **V730** – Siegbildschirm neu (Hintergrund mit Nano Banana Pro).
- **V729** – WASD-Steuerung, Tasche auf Q, 60-FPS-Deckel am Desktop.
- **V724–V727** – dunkler Tod-Bildschirm «YOU DIED!», Statistik RU/Hetzner getrennt, Tutorial-Shop entschlackt.

---

## 2. Plattformen und Links

| Was | Wo |
|---|---|
| Spiel (international) | https://playcapybarasquad.com |
| Spiel (Russland) | https://capybarasquad.ru |
| PC-Rahmen | https://playcapybarasquad.com/desk.html |
| Prüfbilder | https://playcapybarasquad.com/review/ |
| VK-Gruppe | https://vk.ru/playcapybarasquad |
| Repo | https://github.com/playoff-chuck/capybara-assets |
| To-do-Artefakt | https://claude.ai/artifact/4ycnnRWFmDtsfsqav79rbV |
| Domain | playcapybarasquad.com (Namecheap, seit 04.11.2026), capybarasquad.ru |

**Test-Links** (immer als volle URL, z. B. `https://playcapybarasquad.com/?test=w30`):
`?test=fly · fly2–4 · wNN · hack · tips · cert · nuts · nuts2–4 · thief · wolfad · weed · weed3–5 · blk · mag · elite · peek · daily · tear · egg1–5 · laser · laser10/26/74/109/134 · shock · ton`, außerdem `?wow=1`, `?fx=1…9`, `?lang=es|pt|ru`, `?full=1`, `?src=rustore`.

---

## 3. Projektstruktur (Repo)

```
capybara-assets/
├── site/                 ← das Spiel (wird 1:1 nach /srv/site/www/ deployt)
│   ├── index.html        ← gesamtes Spiel (HTML/CSS/JS), Version in GAME_VER
│   ├── desk.html         ← PC-Rahmen (V735)
│   ├── sw.js, offline.json, manifest.webmanifest  ← Offline/PWA
│   ├── lang/             ← Sprachtabellen en/ru/es/pt(/de) + voice_*.json + names.json
│   ├── img/ bg/ icons/ intro/ fin/ sign/   ← Grafiken (WebP)
│   ├── music/ sfx/       ← Suno-Musik (−20 LUFS) und Klänge (44,1 kHz)
│   └── fonts/            ← lokale Schriften (Bangers, Baloo 2, Oswald, Nunito)
├── server/               ← Server-Code, stündlich vom Hetzner-Server gesichert (ohne Secrets/Daten)
│   ├── api/app.py, csfilter.py   ← capy-api (Bestenliste, Speichern, Events, Admin, Rufzeichen-Filter)
│   ├── caddy/Caddyfile
│   ├── privacy/, privacy_ru/     ← Datenschutzseiten
│   └── root/                     ← Betriebsskripte (Deploy, Statistik, Drive, Play-Release, Backups, crontab)
├── tools/                ← Patch-Skripte (patchNNN.py), Sprach-Skripte (langNNN.py, i18n_*), Testbots
├── release/              ← AAB/APK 1.0.0 und 1.0.1, twa-manifest.json
├── sprites/, sprites512/, design/, voice/, dj/, duel/, medal/, pro/, intro/, gen_loop/, bg/, sfx/
│                         ← Rohmaterial und Quellen der Grafiken, Stimmen, Musik
├── review/               ← Prüfbilder, Simulationsberichte
└── uebergabe/            ← alte Übergabe-Datei
```

---

## 4. Die Teile des Systems

**Spiel (Client)** – eine einzige `site/index.html`, läuft im Browser, als PWA, als TWA in Google Play und als WebView in RuStore. Alle Schriften, Bilder, Töne kommen von der eigenen Domain.

**Hetzner-Server** (Nürnberg, Projekt «splatsquad»)
- **Caddy** – Webserver für playcapybarasquad.com, Zugriffslogs `/var/log/caddy/com_access.log`
- **capy-api** – Bestenliste (eine gemeinsame Rangliste), Cloud-Speicher, Feedback, Events, Spielerprofile, Admin-Analyse, HQ-Reparatur `/api/pin`
- **splatmcp** – MCP-Connector «Splat_Server», über den Claude auf dem Server arbeitet
- Cronjobs: `capy_git_sync.sh` (stündlich :17, Server-Code → GitHub), Tagesstatistik, Drive-Export, Backups

**RU-Server** (Timeweb Cloud, Nowosibirsk) – Spiegel capybarasquad.ru, Daten russischer Spieler bleiben in Russland (152-ФЗ). Spieler in Russland (Seite .ru oder russische Zeitzone) senden Statistik/Profil dorthin; Bestenliste, Speichern und Feedback laufen für alle über Hetzner (V726).

**Stores** – Google Play (privates Entwicklerkonto Martin, ohne Russland; EN/ES/PT) und RuStore (Konto Lena, nur Russisch).

**Externe Dienste** (nur mit Freigabe und Kostenschätzung): Nano Banana Pro (Grafik, ~0,14 $/Bild), HeyGen-API (Martins geklonte Stimme für Blue; Rosie = Stimme Keeva), Suno Pro (Musik), Google Drive (Spieler-Tabellen).

**Beget-Server** (Chuck/Venturebox) gehört **nicht** zum Spiel und wird nie angefasst.

---

## 5. Feste Regeln

1. Spiel komplett auf **Englisch** im Code, Übersetzungen über `site/lang/*.json`. Projekt-Dokumente auf Deutsch. «Capybara Squad» wird nie übersetzt.
2. **Zielgruppe 13+**, keine echten Namen – Bestenliste nur mit erfundenem Rufzeichen und Filter gegen Beleidigungen/echte Namen.
3. **Keine fremden Marken und Figuren** (kein «Tetris»), **keine fremden Server** (alles lokal), Töne nur CC0 oder mit geklärter Lizenz.
4. **Kein Militär-Ton**: MENU statt HQ, SHOP statt Armory, Kills heißen «Splats».
5. **Nur eine Schwierigkeit**, für Spieler unsichtbar. Je Wellenstart höchstens **eine** Neuheit, vorgestellt in einem kurzen Fenster.
6. **Nichts verschiebt sich** auf den Screens, wenn Werte sich ändern oder Fenster aufgehen. Nur die rosa Wellennummer tanzt; sie hat die niedrigste Priorität.
7. **Immer nur ein Fenster.** Jedes Angebotsfenster hält das Spiel an. Angebote frühestens 30 s nach dem letzten Fenster, zwischen zwei Angeboten 95 s.
8. Preise immer mit Goldmünze 🪙, nie «ЗОЛОТА».
9. **Bezahlte Dienste** nur mit Martins Zustimmung und Kostenschätzung, danach Kosten melden.
10. **Balancing nur auf Martins Wunsch**; Prinzip «linear W1→W150». Ziel: mindestens 80 % kommen bis zum Ende.
11. **Secrets nie** in Chat, Dokumente oder Repo. Konsolen (Google Play, RuStore) bedient nur Martin.
12. Test-Links immer als volle URL. Keine allgemeinen «bitte testen»-Punkte für Martin – Claude testet selbst.
13. Fehlerlisten: jeden Punkt nachstellen, Ist/Soll zeigen, einzeln freigeben lassen.
14. RU-Anrede: W1–30 «напарник», ab W31 «дружище», ab W61 «друг».
15. Martins Stimme gehört immer zu **Blue**, nie zu Rosie.

Vollständiges Regelwerk: «Capybara – Regelwerk ablauforientiert (V637)» + «Regelwerk Nachtrag V631–V695» im claude.ai-Projekt, danach die «Entscheidungen»-Nachträge.

---

## 6. Spielregeln kurz

- **Welt:** 5 Kontinente × 6 Orte × 5 Wellen = 150 Wellen. Südamerika 1–30 → Afrika 31–60 → Asien 61–90 → Nordamerika 91–120 → Antarktis 121–150. Australien «Soon».
- **Kurs:** 11 Lektionen im Duolingo-Stil, danach Urkunde der «Capybara Academy».
- **Neues nur in ungeraden Wellen**; gerade Wellen: Boss-Hack, Wild Cards, Geschenke.
- **Figuren:** Blue und Rosie (Helden), General Bristle, Major Ledger (Zahlmeister), Doc Hazel (Sanitäterin), Coach Ollie.
- **Boss-Hack:** Duell um Gold, erster gratis in W5, ab dem zweiten Einsatz 25/50/100 %.
- **Nuts-Abstecher** (RU АНОМАЛИЯ) nach W30/60/90/120: 30 Level, Boss alle 10, Lucky Supply alle 5, eigene Wirtschaft.
- **Tod:** Checkpoint = erste Welle des aktuellen Ortes. Dunkler Bildschirm «YOU DIED!».
- **Finale:** nach W150 Abspann, «WORLD TOUR COMPLETE!», kein Endlos-Modus.
- **Geschäftsmodell (geplant):** 60 Wellen + 60 Nuts-Level gratis, Rest per Kauf (RuStore 199 ₽ alle / 99 ₽ ein Kontinent, Google Play 2,49 € / 1,29 €) oder über eingeladene Freunde. Browser-Version ab W61 gesperrt mit Link in die App.
- **Steuerung:** Tasten-Kapsel oder Wischen; am PC Pfeile/WASD, Q = Tasche, T = Shop, Leertaste = fallen lassen bzw. Hauptknopf im Fenster.

---

## 7. Entscheidungen (Chronik)

Neueste oben.

| Datum | Entscheidung |
|---|---|
| 29.11. | PC-Ansicht im Handy-Rahmen `/desk.html` (V735); PC-Bedienung beim Drücken, Leertaste/Enter = Hauptknopf, Boss-Hack 6:6 immer wiederholen (V734) |
| 28.11. | Tutorial-Lektion «YOUR CONTROLS» mit Pfeil auf ⓘ (V733) |
| 27.11. | Nuts nach dem Finale offen (V731); LEVEL 3 PACK zum regulären Preis (V732) |
| 18.11. | Siegbildschirm wie Tod-Bildschirm, Hintergrund Nano Banana Pro (V730); Kontrollpunkte nur 08:00 und 20:00 |
| 16.11. | Tutorial-Bauschritt: Steine halten max. 12 s (V729); WASD auch bei RU-Belegung; Tutorial-Shop entschlackt (V727) |
| 15.11. | Alles laufend auf GitHub sichern (`capy_git_sync.sh` stündlich); Spieler in Russland → RU-Server, Statistik zusammenzählen (V726); Billing einbauen, Preise festgelegt; Google-Play-Händlerkonto als Privatperson Österreich; dunkler Tod-Bildschirm (V724) |
| 14.11. | Browser-Version ab W61 gesperrt, Freischalten nur in der App |
| 13.11. | Jedes Angebotsfenster hält das Spiel an; Gerätetests auf in Russland verbreitete Handys; Firebase Test Lab gestrichen (Pre-Launch-Bericht von Google Play statt dessen); RU-Anrede nach Kontinent |
| 11.11. | Regelwerk ablauforientiert (V637); Umfang gratis 60 + 60, Zusatzpaket 90 + 90; RuStore-Name; VK-Gruppe; Stapelreihenfolge der Meldungen |
| 10.11. | Russischer Markt hat Vorrang: RuStore + eigener RU-Server (Timeweb Nowosibirsk), Google Play ohne Russland (EN/ES/PT); Modell «2 Kontinente gratis, dann Ticket oder 3 Freunde» |
| 09.11. | Keine Simulationen mehr bis echte Testspiele da sind |
| 07.11. | Schwierigkeit bleibt, bis Rückmeldungen der Tester da sind |
| 05.11. | Ziel: ≥ 80 % spielen bis W150; Logo final (Capybara mit Kanone auf drei Camo-Steinen) |
| 04.11. | Domain playcapybarasquad.com; 13+; Händlerstatus «kein Händler»; «nichts verschiebt sich»; 7× Logo = Dev-Modus |
| 03.11. | Branding **Capybara Squad**; nur ein unsichtbarer Modus; Weltkarte mit Nuts-Territorien; je Welle max. eine Neuheit |
| 02.11. | Hetzner-Server; Play-Console-Konto über Martins altes Google-Konto |

Details: Dateien «Capybara – Entscheidungen <Datum>.md» im claude.ai-Projekt.

---

## 8. Arbeitsweise: Patch, Deploy, Test

**Patch-Ablauf**
1. `git fetch && git reset --hard origin/main`, `GAME_VER` +1
2. `tools/patchNNN.py src dst` mit `rep(a, b)` (zählt Treffer, bricht bei Abweichung ab)
3. lokal testen (siehe unten)
4. Patch per `write_file` auf den Server, sha256 vergleichen
5. auf dem Server: `bash /root/capy_patch_deploy.sh NNN "Nachricht" sha16`
   (wendet an → `python3 tools/make_offline.py site` → commit/push → `rsync -a --exclude logos site/ /srv/site/www/` → `deploy_ru.sh` für den RU-Spiegel)
6. Eintrag in die neueste Übergabe/Entscheidungen

**Testen**
- Playwright/Chromium in Handy-Breiten **412×915, 384×760, 360×640** (Problemgerät 360×640), keine Skriptfehler, betroffene Wellen per Test-Link anspielen.
- localStorage: `capy-reset=276`, `tarnturm-tut=1`, `tarnturm-terms=1`; Zustand über `window.__TT.S`; API abfangen.
- Testkopien nur unter `/root/wtest/wNNN`, danach löschen.
- Werkzeuge: `tools/tutbot.py` (nach jeder Kurs-Änderung), `tools/autotest60.py` + `autotest_auswertung.py`, `tools/check_map.js` (vor Karten-Änderungen), `tools/i18n_crawl2.py`, `tools/bubbles_report.py`, `tools/videotest.py`.

**Übersetzungen** – Schlüssel hinten in `site/lang/*.json` anhängen; Toasts werden an « · » geteilt, jeder Teil braucht einen eigenen Schlüssel. Regeln für Übersetzer: `site/lang/README.md`.

**Google Play** – Releases macht Claude selbst (nur Test-Tracks) über `server/root/play_release.py`.

---

## 9. Gedächtnis des Projekts

Wissen über das Projekt liegt an vier Stellen:

1. **claude.ai-Projekt «Capybarasquad»** (Hauptgedächtnis, ~220 Dokumente)
   - **Übergaben** «Capybara – Übergabe <Datum Uhrzeit>.md»: Live-Version, Server, Fertig, Offen Martin, Offen Claude, offene Fragen, Arbeitsweise. Neueste zählt.
   - **Entscheidungen** «Capybara – Entscheidungen <Datum>.md»: jede neue Entscheidung Martins mit V-Nummer.
   - **Regelwerk** «Regelwerk ablauforientiert (V637)» + «Nachtrag V631–V695»: einzige gültige Regelsammlung.
   - Berichte: Megatest, Mega-Check, Simulationen, Sprachprüfungen, Kriterienkatalog Testbot, Prüfkriterien Perspektiven, Google-Play-Anleitung, Store-Karten, Trailer-Drehbuch.
2. **Claude-Memory** (Projekt-Speicher): Kurzfassung der Entscheidungen, Martins Vorlieben für Listen und Berichte (neueste Punkte oben, Erledigtes einzeilig), Kontrollpunkte 08:00/20:00.
3. **Skills**: `/neu` (neuer Arbeitschat mit Status, Todo und Link aus der neuesten Übergabe), früher `/capybara-morgen` und `/tarnturm-morgen`.
4. **Dieses Repo**: Code, Commits (jede Version mit Beschreibung), Server-Code unter `server/`, dieses README.

**Regel bei Widerspruch:** Martins neueste Entscheidung gilt, sonst der Code-Stand der Live-Version.

---

## 10. Offene Punkte

**Martin**
- Google-Play-Händlerkonto (Privatperson Österreich) einrichten, sobald Google die Identität bestätigt hat – Voraussetzung für Billing.
- RuStore-Konto später auf Martins ИП umstellen (geplant).
- Beim öffentlichen Google-Play-Start Australien, Korea und Saudi-Arabien weglassen (IARC: simuliertes Glücksspiel).
- HeyGen: je 3 Sprüche für Spielanfang, Spielmitte und Spielende aufnehmen.

**Claude**
- **Billing** einbauen: RuStore 199/99 ₽, Google Play 2,49/1,29 €; FPS-Check vor dem Kauf; Freiliste am Server.
- **Leistung auf schwachen Handys** (Samsung A03s, Ziel ≥ 20 FPS statt 12): adaptive Auflösung, 30-FPS-Deckel, weniger Effekte.
- **Weißer Blitz beim App-Start** beobachten; falls weiter sichtbar, Versionsprüfung/Neuladen (V703) prüfen.
- Admin-«Analyse»-Trichter auf **11 Lektionen** umstellen (seit V733).
- «Neue Ausrüstung / Mega Deal» muss das Spiel ebenfalls anhalten (Stand V695 offen – prüfen).
- Mega-Check prüft bisher nur 30 s/45 s, nicht den 95-s-Abstand zwischen Angeboten.
- PT-Sprachclip «nice» per HeyGen (freigegeben).
- **Reels RU/EN** aus Trailer V10, Endkarte mit Link zum Browserspiel und Store-Logos «СКОРО/SOON».
- Drive-Tabellen und Admin-Statistik im Spiel zählen RU- und Hetzner-Server noch getrennt.
- Regelwerk V696–V735 in ein Dokument nachtragen; restliche Schriften < 11 px vergrößern.
- RU-Untertitel für Nuts «30 levels · no mercy · boss every 10».

**Wartet auf Rückmeldung**
- Balancing erst nach Rückmeldungen der Tester (ca. 10–25 Freunde).
