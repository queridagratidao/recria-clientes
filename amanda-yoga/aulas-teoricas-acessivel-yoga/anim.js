// Motor de animação determinístico: render(t) posiciona tudo no tempo t (segundos).
const E = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.pow(1 - x, 3);           // easeOutCubic
const IO = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);              // smoothstep
const D = 0.7;   // duração das entradas
function fx(el, k) {
  const f = el.dataset.fx || 'up';
  let tr = '';
  if (f === 'up') tr = `translateY(${(1 - k) * 34}px)`;
  else if (f === 'left') tr = `translateX(${(1 - k) * -60}px)`;
  else if (f === 'right') tr = `translateX(${(1 - k) * 60}px)`;
  else if (f === 'scale') tr = `scale(${0.6 + 0.4 * k})`;
  else if (f === 'grow') tr = `scaleX(${k})`;
  el.style.transform = tr;
  el.style.opacity = (f === 'grow') ? 1 : k;
  if (f === 'grow' && k === 0) el.style.opacity = 0;
}
function render(t) {
  let sig = '';
  document.querySelectorAll('.sc').forEach(sc => {
    const s = +sc.dataset.s, e = +sc.dataset.e;
    const o = Math.min(IO((t - s) / 0.6), IO((e - t) / 0.6));
    sc.style.opacity = o; sc.style.display = o > 0 ? 'block' : 'none';
    if (o <= 0) return;
    sig += sc.id + o.toFixed(3);
    sc.querySelectorAll('[data-in]').forEach(el => {
      const a = +el.dataset.in, d = +(el.dataset.d || D);
      let k = E((t - a) / d);
      if (el.dataset.out) k = Math.min(k, IO((+el.dataset.out - t) / 0.5));
      fx(el, k); sig += k.toFixed(3);
      if (el.dataset.count) {
        const v = Math.round(+el.dataset.count * E((t - a) / (+el.dataset.cd || 2.2)));
        el.textContent = (el.dataset.pre || '') + v.toLocaleString('pt-BR');
        sig += v;
      }
    });
    sc.querySelectorAll('[data-hl]').forEach(el => {           // destaque (cor) a partir de um tempo
      const on = t >= +el.dataset.hl && (!el.dataset.hlo || t < +el.dataset.hlo);
      el.classList.toggle('on', on); sig += on ? 1 : 0;
    });
  });
  const tr = document.getElementById('track');
  if (tr && window.TRACK) {
    let o = 0, cur = -1;
    TRACK.forEach(([a, b, i]) => { const q = Math.min(IO((t - a) / 0.6), IO((b - t) / 0.6)); if (q > 0) { o = Math.max(o, q); cur = i; } });
    tr.style.opacity = o; sig += 'T' + o.toFixed(3) + cur;
    [...tr.children].forEach((c, i) => { c.className = i === cur ? 'on' : (i < cur ? 'done' : ''); });
  }
  return sig;
}
window.render = render;
