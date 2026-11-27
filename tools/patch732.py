# V732: «LEVEL 3 PACK» im Turm-Menü – MG, Kanone, Frost, MG auf Stufe 3 zum regulären Preis (Martin 27.11.)
import sys, os, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const GAME_VER = "V731";', 'const GAME_VER = "V732";')
rep('function allIn(t) {',
 '''function lv3Plan(t) {   /* V732: Stufe-3-Paket – gleiche Zusammenstellung wie ALL IN, aber nur bis Stufe 3, regulärer Preis */
  const T = 3, L = limits(Math.max(1, S.wave)), up = (k, from) => { let c = 0; for (let l = from; l < T; l++) c += lvlCost(k, l); return c; };
  const have = {}; t.w.forEach(w => have[w.type] = (have[w.type] || 0) + 1);
  let free = L.weapons - t.w.length; const add = [];
  for (const k of ["mg", "kan", "frost", "mg"]) { if (free <= 0 || !unlocked(k)) continue; if ((have[k] || 0) > 0) { have[k]--; continue; } add.push(k); free--; }
  let cost = 0; t.w.forEach(w => cost += up(w.type, w.lvl)); add.forEach(k => cost += WEAP[k].cost + up(k, 1));
  return { add, cost, price: cost };
}
function lv3Pack(t) {
  const p = lv3Plan(t); if (!p.cost || S.gold < p.price) { snd("nope"); return; }
  S.gold -= p.price; t.w.forEach(w => { if (w.lvl < 3) w.lvl = 3; }); p.add.forEach(k => t.w.push({ type: k, lvl: 3, cd: 0 }));
  snd("powerup"); setTimeout(() => snd("shopBuy"), 150); praise("LEVEL 3!", 2, "Great!"); fxText(t.x, t.y, `PACK −${p.price}`, "#f2cf5b"); renderSheet();
}
function allIn(t) {''')
rep('''<span class="aiPrice">${p.price}<small>gold</small></span></button>`; } }''',
 '''<span class="aiPrice">${p.price}<small>gold</small></span></button>`; } }
  if (maxLvl() > 3) { const p = lv3Plan(t); if (p.cost) h += `<button id="sLv3" class="allIn lv3" ${S.gold < p.price ? "disabled" : ""}><i class="aiMark">◆</i><span class="aiTxt"><b>LEVEL 3 PACK</b><small>${[...t.w.map(w => w.type), ...p.add].map(k => WEAP[k].name).join(" · ")} · Level 3</small></span><span class="aiPrice">${p.price}<small>gold</small></span></button>`; }   /* V732 */''')
rep('  if (b.id === "sAllIn") { allIn(t); return; }', '  if (b.id === "sAllIn") { allIn(t); return; }\n  if (b.id === "sLv3") { lv3Pack(t); return; }   /* V732 */')
rep('/* ALL IN: klein und edel; ab Welle 20 Premium (Gold, Glanz) */',
 '/* ALL IN: klein und edel; ab Welle 20 Premium (Gold, Glanz) */\n.allIn.lv3{margin-top:6px}   /* V732 */')
open(dst, 'w', encoding='utf-8').write(s)
# Übersetzungen
d0 = os.path.join(os.path.dirname(os.path.abspath(dst)), "lang")
NEW = {"LEVEL # PACK": ("НАБОР · УРОВЕНЬ #", "PAKET · STUFE #", "PACK · NIVEL #", "PACOTE · NÍVEL #"),
       "LEVEL #!": ("УРОВЕНЬ #!", "STUFE #!", "¡NIVEL #!", "NÍVEL #!"),
       "PACK −#": ("НАБОР −#", "PAKET −#", "PACK −#", "PACOTE −#")}
for i, lg in enumerate(["ru", "de", "es", "pt", "en"]):
    p = os.path.join(d0, lg + ".json")
    if not os.path.exists(p): continue
    d = json.load(open(p, encoding="utf-8")); n = 0
    for k, v in NEW.items():
        if k not in d: d[k] = k if lg == "en" else v[i]; n += 1
    open(p, "w", encoding="utf8").write(json.dumps(d, ensure_ascii=False, indent=0) + "\n"); print(lg, "+", n)
