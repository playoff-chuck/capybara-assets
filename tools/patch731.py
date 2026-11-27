import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a)); s = s.replace(a, b)
rep('const GAME_VER = "V730";', 'const GAME_VER = "V731";')
rep('function nzAvailable(c) { return nzReached(c) || nzUnl().includes(c); }',
 'function nzEver(c) { const b = NZ_BASES[c]; let cp = 0; try { cp = window.__cpGet ? +window.__cpGet() || 0 : 0; } catch (e) {} return nzUnl().includes(c) || getBest("pro") > b || cp > b; }   /* V731: einmal erreicht = für immer offen (auch nach W150) */\nfunction nzAvailable(c) { return nzReached(c) || nzEver(c); }')
rep('function startDetour(c) {', 'function startDetour(c, solo) {   /* V731: solo = ohne laufende Tour (z. B. nach dem Finale), Ende → Hauptmenü */')
rep('  const fr = buildSave(); if (!fr) return; LS.del("capy-nz-save"); NZ.frozen = fr; window.__NZF = fr; NZ.first = nzFirstOpen(c); NZ.ending = false;\n  const seen = { ...(S.seen || {}) };',
 '  const fr = solo ? null : buildSave(); if (!fr && !solo) return; LS.del("capy-nz-save"); NZ.frozen = fr; window.__NZF = fr; NZ.first = solo ? false : nzFirstOpen(c); NZ.ending = false; NZ.solo = !!solo;\n  const seen = { ...((S && S.seen) || {}) };\n  if (solo) { const b = NZ_BASES[c]; try { for (const k of Object.keys(INTRO_MON)) if (monFrom(k) <= b) seen[k] = true; for (const k of Object.keys(UNLOCK_NAME)) if (unlockedAt(k) <= b) seen["g:" + k] = true; if (b >= ELITE_FROM) seen["g:elite"] = true; } catch (e) {} }   /* V731: Vorstellungen gelten als gesehen */')
rep('mainW: Math.max(1, Math.min(NZ_BASES[c], +fr.wave || NZ_BASES[c])) };', 'mainW: fr ? Math.max(1, Math.min(NZ_BASES[c], +fr.wave || NZ_BASES[c])) : NZ_BASES[c] };')
rep('NZ.frozen = null; window.__NZF = null; NZ.ending = false;\n  if (!fr || !loadGame(fr)) { $("btnHQ").click(); return; }',
 'NZ.frozen = null; window.__NZF = null; NZ.ending = false; NZ.solo = false;\n  if (!fr || !loadGame(fr)) { $("btnHQ").click(); return; }')
rep('      const open = w > NZ_BASES[c] || nzUnl().includes(c);', '      const open = w > NZ_BASES[c] || nzEver(c);')
rep('      if (!running && !hasSave) { label(nm, `NUTS · ${nzWord(c)}`, "Start your tour first · the Nuts detour opens from the pause menu"); try { snd("uiTap"); } catch (er) {} return; }',
 '      if (!running && !hasSave) { label(nm, `NUTS · ${nzWord(c)}`, `${NZ_MAX} levels · no mercy · best L${nzBest(c)}`); try { snd("start"); } catch (er) {} hide(); setTimeout(() => { try { for (const id of ["ovStart", "ovOver", "ovPause"]) $(id).hidden = true; startDetour(c, true); } catch (er) {} }, 80); return; }   /* V731: nach dem Finale direkt in die Höhle */')
open(dst, 'w', encoding='utf-8').write(s)
