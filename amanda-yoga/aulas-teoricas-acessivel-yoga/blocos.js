// Converte tempos relativos a blocos (data-b + data-o / data-sb, data-eb) em tempos absolutos, usando window.BS (inícios dos blocos) e window.END.
(function () {
  const S = i => BS[i - 1], E = i => (i < BS.length ? BS[i] - 0.25 : END);
  document.querySelectorAll('.sc[data-sb]').forEach(sc => {
    sc.dataset.s = Math.max(0, S(+sc.dataset.sb) - 0.35);
    sc.dataset.e = E(+(sc.dataset.eb || sc.dataset.sb));
  });
  document.querySelectorAll('[data-b]').forEach(el => {
    const b = +el.dataset.b, o = +(el.dataset.o || 0);
    const len = E(b) - S(b);
    el.dataset.in = S(b) + (o < 1 && el.dataset.frac !== undefined ? o * len : o);
    if (el.dataset.hlb) { el.dataset.hl = S(+el.dataset.hlb); el.dataset.hlo = E(+el.dataset.hlb); }
  });
  document.querySelectorAll('[data-hlb]').forEach(el => { el.dataset.hl = S(+el.dataset.hlb); el.dataset.hlo = E(+el.dataset.hlb); });
  if (window.TRACKB) window.TRACK = TRACKB.map(([a, b, i]) => [S(a) - 0.35, E(b), i]);
})();
