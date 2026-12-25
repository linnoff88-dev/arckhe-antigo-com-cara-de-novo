const $ = s => document.querySelector(s), L = TEXTOS[new URLSearchParams(location.search).get('l')] ? new URLSearchParams(location.search).get('l') : 'pt', T = TEXTOS[L];
document.documentElement.lang = { pt: 'pt-BR', en: 'en', es: 'es' }[L];
document.querySelectorAll('[data-t]').forEach(e => e.textContent = T[e.dataset.t]);
document.querySelectorAll('[data-l]').forEach(e => e.classList.toggle('on', e.dataset.l === L));
document.querySelectorAll('[data-guia]').forEach(e => e.href = '../guia/' + (L === 'pt' ? '' : L + '/'));
document.title = T.aba + ' · ' + T.nome; $('meta[name=description]').content = T.lead;
document.querySelectorAll('[data-lado]').forEach(e => e.textContent = T.lados[e.dataset.lado] + (e.dataset.b[1] === '+' ? ' +' : ' −'));
document.querySelectorAll('[data-marca] small').forEach((e, i) => e.textContent = T.nomes[i]);
const CODIGO = { PROXIMA: '0x000000D2', ANTERIOR: '0x000000D3' }, SIMB = { PROXIMA: '⏭', ANTERIOR: '⏮' };
const E = { e: 22, d: 23, vento: 4, vol: 12, mus: 1, etapa: 0, re: false, marca: null, log: [], conhece: {} };
const msg = (t, c = '') => { $('#msg').textContent = t; $('#msg').className = 'msg ' + c; };
const pronto = () => E.conhece.PROXIMA && E.conhece.ANTERIOR;
function pinta() {
  const g = n => n.toFixed(1).replace('.', L === 'en' ? '.' : ',') + '°';
  $('#a-e').textContent = $('#n-e').textContent = g(E.e); $('#a-d').textContent = $('#n-d').textContent = g(E.d);
  $('#a-v').textContent = '▮'.repeat(E.vento) + '▯'.repeat(8 - E.vento); $('#n-v').textContent = E.vento; $('#n-barra').style.setProperty('--v', E.vento / 8 * 100 + '%');
  $('#a-txt').textContent = T.conectado; $('#n-mus').textContent = `♪ ${T.musica} ${E.mus}`; $('#n-vol').textContent = '🔊 ' + E.vol;
  $('#tela').className = 'tela ' + (E.etapa === 0 ? 'antiga' : 'nova') + (E.etapa === 3 ? ' grava' : '') + (E.etapa === 4 ? ' commapa' : '') + (E.re ? ' re' : '');
  $('#re').classList.toggle('on', E.re); $('#g-log').textContent = E.log.join('\n');
  $('#g-dica').textContent = E.marca ? T.agora(SIMB[E.marca]) : T.marque;
  document.querySelectorAll('[data-marca]').forEach(b => b.classList.toggle('on', b.dataset.marca === E.marca));
  document.querySelectorAll('#etapas button').forEach((b, i) => { i === E.etapa ? b.setAttribute('aria-current', 'step') : b.removeAttribute('aria-current'); b.classList.toggle('ok', i === 3 && !!pronto()); });
}
function vai(i) { E.etapa = i; E.re = false; E.marca = null; msg(i === 2 && pronto() ? T.pronto : T.msgs[i], i === 2 && pronto() ? 'bom' : ''); pinta(); }
$('#etapas').innerHTML = T.etapas.map(([n, t]) => `<li><button type="button"><b>${n}</b>${t}</button></li>`).join('');
document.querySelectorAll('#etapas button').forEach((b, i) => b.onclick = () => vai(i));
document.querySelectorAll('[data-marca]').forEach(b => b.onclick = () => { E.marca = b.dataset.marca; E.log.push(`MARK_${E.marca} 0x00000001`); msg(T.agora(SIMB[E.marca])); pinta(); });
const lim = (v, a, b) => Math.min(b, Math.max(a, v));
function musica(b) {
  if (E.etapa === 3) {
    if (!E.marca) return msg(T.marque, 'ruim');
    E.log.push(`WM_KEYDOWN ${CODIGO[b]}`, `WM_KEYUP ${CODIGO[b]}`);
    if (b !== E.marca) { E.marca = null; return msg(T.errado, 'ruim'); }
    E.conhece[b] = true; E.marca = null; return msg(pronto() ? T.pronto : T.falta, 'bom');
  }
  if (E.etapa && !E.conhece[b]) return msg(T.mudo, 'ruim');
  E.mus = b === 'PROXIMA' ? E.mus % 9 + 1 : (E.mus + 7) % 9 + 1; msg(T.trocou, 'bom');
}
document.querySelectorAll('[data-b]').forEach(el => el.onclick = () => {
  const b = el.dataset.b;
  if (CODIGO[b]) musica(b);
  else if (b === 're') { E.re = !E.re; msg(E.re ? T.reon : T.reoff, 'bom'); }
  else if (b === 'ar') E.vento = E.vento % 8 + 1;
  else if (b[0] === 'v') E.vol = lim(E.vol + (b[1] === '+' ? 1 : -1), 0, 30);
  else E[b[0]] = lim(E[b[0]] + (b[1] === '+' ? .5 : -.5), 16, 30);
  pinta();
});
const R = [null, null, null, null];
$('#perg').innerHTML = T.perg.map((p, i) => `<div class="perg"><span>${p}</span><div role="group"><button type="button" data-p="${i}" data-r="1">${T.sim_}</button><button type="button" data-p="${i}" data-r="0">${T.nao}</button></div></div>`).join('');
document.querySelectorAll('[data-p]').forEach(b => b.onclick = () => {
  R[b.dataset.p] = b.dataset.r === '1';
  document.querySelectorAll(`[data-p="${b.dataset.p}"]`).forEach(x => x.setAttribute('aria-pressed', x === b));
  const [perigo, arq, copia, dono] = R;
  const [k, c] = perigo ? ['vm', 'vm'] : R.includes(null) ? [null, ''] : !dono ? ['dono', 'vm'] : !arq ? ['arq', 'am'] : !copia ? ['copia', 'am'] : ['vd', 'vd'];
  $('#res').textContent = k ? T.res[k] : ''; $('#res').className = 'res ' + c;
});
vai(0);
