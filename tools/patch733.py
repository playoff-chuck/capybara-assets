# V733: Neue Lektion 2 «YOUR CONTROLS» im Tutorial – zeigt die Steuer-Kapsel und die gezeichnete Wisch-Hilfe (ⓘ) (Martin 28.11.)
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const GAME_VER = "V732";', 'const GAME_VER = "V733";')
rep('''const TUT_STEPS = [   /* V570: Kurs mit 10 Lektionen */
  { t: "DROP A BLOCK", s: "Tap DROP. Blocks are your ground.", at: "bDrop", ar: "drop", done: () => (TUT.dropTap || 0) > 0 },''',
'''const TUT_STEPS = [   /* V570: Kurs mit 10 Lektionen · V733: 11 mit «YOUR CONTROLS» */
  { t: "DROP A BLOCK", s: "Tap DROP. Blocks are your ground.", at: "bDrop", ar: "drop", done: () => (TUT.dropTap || 0) > 0 },
  { t: "YOUR CONTROLS", s: "Buttons or swipes – both work. Tap ⓘ in your controls to see the swipe moves. Tap again to play on.", at: "bInfo", ar: "ctrl", ic: 10, enter: () => { TUT.gOpen = 0; }, done: () => (TUT.gOpen && !S.gestInfo) || TUT.t >= 45 },   /* V733: Steuerung (Martin 28.11.) */''')
# Wisch-Hilfe offen? merken (läuft auch, wenn das Spiel steht)
rep('''const TUT_PRAISE = ["goodjob",''', '''setInterval(() => { try { if (TUT.on && (TUT_STEPS[TUT.step] || {}).ar === "ctrl" && S && S.gestInfo) TUT.gOpen = 1; } catch (e) {} }, 120);   /* V733 */
const TUT_PRAISE = ["goodjob",''')
# Symbol je Lektion
rep('''style="background-image:url(img/tut_ic' + i + '.webp?v=570)">''', '''style="background-image:url(img/tut_ic' + (TUT_STEPS[i].ic != null ? TUT_STEPS[i].ic : i > 1 ? i - 1 : i) + '.webp?v=570)">''')
# Welle wartet bis zum Ring-Schritt (jetzt Index 7)
rep('if (TUT.step < 6) { S.waveCD = Math.max(S.waveCD, 6); S.inWave = false; }', 'if (TUT.step < 7) { S.waveCD = Math.max(S.waveCD, 6); S.inWave = false; }')
# Steine im Kurs flach setzen – auch in der Steuer-Lektion
rep('/DROP A BLOCK|TURN YOUR BLOCKS/.test(TUT_STEPS[TUT.step].t)', '/DROP A BLOCK|YOUR CONTROLS|TURN YOUR BLOCKS/.test(TUT_STEPS[TUT.step].t)')
# Comic-Pfeil auf ⓘ
rep('''        let k = { drop: 0, splat: 0, build: 1,''', '''        if (ar === "ctrl") { if (S.gestInfo) return null; const r = vis(document.getElementById("bInfo")); return r ? { left: r.left, right: r.right, top: r.top, bottom: r.bottom, width: r.width, height: r.height, side: 1 } : null; }   /* V733 */
        let k = { drop: 0, splat: 0, build: 1,''')
rep('<b>10 LESSONS FROM THE PRO</b>', '<b>11 LESSONS FROM THE PRO</b>')
open(dst, 'w', encoding='utf-8').write(s)
d0 = os.path.join(os.path.dirname(os.path.abspath(dst)), "lang")
NEW = {"YOUR CONTROLS": ("ТВОЁ УПРАВЛЕНИЕ", "DEINE STEUERUNG", "TUS CONTROLES", "SEUS CONTROLES"),
       "Buttons or swipes – both work. Tap ⓘ in your controls to see the swipe moves. Tap again to play on.": (
         "Кнопки или свайпы – работает и то и другое. Жми ⓘ на панели – покажем жесты. Жми ещё раз, чтобы играть дальше.",
         "Knöpfe oder Wischen – beides geht. Tippe auf ⓘ in deiner Steuerung, dann siehst du die Wisch-Gesten. Nochmal tippen, weiter geht's.",
         "Botones o deslizar: las dos cosas valen. Toca ⓘ en tus controles para ver los gestos. Toca otra vez para seguir.",
         "Botões ou deslizar – os dois funcionam. Toque em ⓘ nos controles para ver os gestos. Toque de novo para continuar."),
       "11 LESSONS FROM THE PRO": ("11 УРОКОВ ОТ ПРОФИ", "11 LEKTIONEN VOM PROFI", "11 LECCIONES DEL PRO", "11 LIÇÕES DO PROFISSIONAL")}
for i, lg in enumerate(["ru", "de", "es", "pt", "en"]):
    p = os.path.join(d0, lg + ".json")
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding="utf-8")); n = 0
    for k, v in NEW.items():
        if k not in d: d[k] = k if lg == "en" else v[i]; n += 1
    open(p, "w", encoding="utf8").write(json.dumps(d, ensure_ascii=False, indent=0) + "\n"); print(lg, "+", n)
