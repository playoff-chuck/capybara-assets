# V734 (Martin 29.11., PC): Shop/Pocket/Wave reagieren schon beim Drücken · Leertaste/Enter bestätigt Fenster · Boss-Hack 6:6 immer Wiederholung
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const GAME_VER = "V733";', 'const GAME_VER = "V734";')
# 3: Gleichstand immer neu spielen (vorher nur bei bezahltem Hack)
rep('if (mine === 6 && !window.__hkFree) { toast(', 'if (mine === 6) { toast(')
# 1 + 2
rep('''document.addEventListener("visibilitychange", () => { if (document.hidden && S.started''',
'''/* V734: Shop/Pocket/Wave schon beim Drücken (am PC ging der Klick verloren, wenn Maus beim Loslassen nicht mehr auf dem Knopf war) */
["bBuild", "bPocket", "bWave"].forEach(id => { const el = $(id); if (!el) return;
  el.addEventListener("pointerdown", e => { if (e.button) return; el.__pdT = performance.now(); el.__syn = 1; try { el.click(); } finally { el.__syn = 0; } });
  el.addEventListener("click", e => { if (el.__syn || e.detail === 0) return; if (performance.now() - (el.__pdT || 0) < 1500) { e.stopImmediatePropagation(); e.preventDefault(); } }, true); });
/* V734: Leertaste/Enter = Hauptknopf des offenen Fensters (PC) */
window.__primBtn = () => { try {
  if (S && S.duel && $("hackRes") && $("hackRes").hidden) return null;   // Hack-Duell: Tasten gehören dem Spiel
  let best = null, ba = 0;
  document.querySelectorAll("button").forEach(b => {
    if (!(b.matches(".btn-accent,.btn-big,.playBtn,.mapPlay") || /▶/.test(b.textContent || ""))) return;   // Hauptknöpfe: orange/groß oder mit ▶
    if (b.disabled || b.closest(".deck") || b.closest("#coach")) return; const r = b.getBoundingClientRect(); if (r.width < 8 || r.height < 8 || r.bottom < 0 || r.top > innerHeight) return;
    const cs = getComputedStyle(b); if (cs.visibility === "hidden" || +cs.opacity === 0 || cs.pointerEvents === "none") return;
    const hit = document.elementFromPoint(Math.min(innerWidth - 1, r.left + r.width / 2), Math.min(innerHeight - 1, r.top + r.height / 2)); if (!hit || !(hit === b || b.contains(hit))) return;   // nicht verdeckt
    const a = r.width * r.height; if (a > ba) { ba = a; best = b; } });
  return best; } catch (e) { return null; } };
window.addEventListener("keydown", e => { try {
  if ((e.key !== " " && e.key !== "Enter") || e.altKey || e.ctrlKey || e.metaKey) return; const t = e.target; if (t && /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)) return;
  const sp = document.getElementById("splash"); if (sp && sp.getClientRects().length && getComputedStyle(sp).display !== "none") { e.preventDefault(); e.stopImmediatePropagation(); if (!e.repeat) sp.click(); return; }   /* Startbild */
  const b = window.__primBtn(); if (!b) return; e.preventDefault(); e.stopImmediatePropagation(); if (e.repeat) return; b.click(); } catch (er) {} }, true);
document.addEventListener("visibilitychange", () => { if (document.hidden && S.started''')
open(dst, 'w', encoding='utf-8').write(s)
