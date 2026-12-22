/**
 * Vâlcea 65+ · Mock-up - logică interactivă
 * Datele (județ + comune, pe ani) sunt în HTML, în blocul <script id="valceaData">.
 * Conținutul implicit (2014 vs 2024, Stănești, filtre) este scris direct în HTML;
 * JS-ul recalculează doar când se schimbă anii, filtrul, căutarea sau comuna selectată.
 */

const DATA = JSON.parse(document.getElementById('valceaData').textContent);
const county = DATA.county;
const communes = DATA.communes;

/* anii disponibili = uniunea anilor din toate seriile de date */
const years = [...new Set([
  ...communes.flatMap(c => Object.keys(c.values).map(Number)),
  ...Object.keys(county.share65).map(Number),
  ...Object.keys(county.medianAge).map(Number),
  ...Object.keys(county.agingIndex).map(Number)
])].sort((a, b) => a - b);

let refYear = years[0];
let cmpYear = years[years.length - 1];
const activeRow = document.querySelector('#communeList .commune-row.active');
let selectedId = (activeRow && activeRow.dataset.id) || 'stanesti';
let activeFilter = 'all';
let searchQuery = '';

/* paleta chart (aceleași valori ca variabilele CSS --chart-*) */
const COLORS = {
  teal: '#0d9488',
  red: '#dc2626',
  amber: '#d97706'
};

const fmt1 = n => Number(n).toFixed(1).replace('.', ',');
const fmt2 = n => Number(n).toFixed(2).replace('.', ',');
const fmtSigned1 = d => (d > 0 ? '+' : d < 0 ? '−' : '') + fmt1(Math.abs(d));
const fmtSigned2 = d => (d > 0 ? '+' : d < 0 ? '−' : '') + fmt2(Math.abs(d));
const normalizeText = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');

function rangeLabel(){
  return refYear === cmpYear ? `${cmpYear}` : `${refYear} → ${cmpYear}`;
}

/* rândurile de bază: valori pentru anul de referință și anul de comparație + rang + clasă */
function getRows(){
  return communes
    .map(c => {
      const current = c.values[cmpYear];
      const base = c.values[refYear];
      const delta = current - base;
      return { ...c, current, base, delta };
    })
    .sort((a, b) => b.current - a.current)
    .map((c, i) => ({
      ...c,
      rank: i + 1,
      cls: c.delta >= 10 ? 'fast' : (c.current >= 39 ? 'high' : '')
    }));
}

const colorFor = c => c.cls === 'fast' ? COLORS.amber : (c.cls === 'high' ? COLORS.red : COLORS.teal);

function renderTexts(){
  const range = rangeLabel();
  document.getElementById('communeListSub').textContent = `Top 6 după ponderea populației de 65+ ani în ${cmpYear}`;
  document.getElementById('compareSub').textContent = `Ponderea populației de 65+ ani în comunele din top · ${range}`;
  document.getElementById('lgBase').textContent = refYear;
  document.getElementById('lgCurrent').textContent = cmpYear;
}

function renderKpis(){
  const setDelta = (id, d, unit) => {
    const el = document.getElementById(id);
    el.className = `kpi-delta ${d > 0 ? 'up' : d < 0 ? 'down' : 'flat'}`;
    const u = unit ? ` ${unit}` : '';
    el.textContent = d > 0
      ? `▲ ${fmtSigned2(d)}${u} față de ${refYear}`
      : d < 0
        ? `▼ ${fmtSigned2(d)}${u} față de ${refYear}`
        : `= 0,00${u} față de ${refYear}`;
  };

  document.getElementById('kpiShareVal').innerHTML = `${fmt2(county.share65[cmpYear])}<small>%</small>`;
  setDelta('kpiShareDelta', county.share65[cmpYear] - county.share65[refYear], 'pp');

  document.getElementById('kpiAgeVal').innerHTML = `${fmt2(county.medianAge[cmpYear])}<small>ani</small>`;
  setDelta('kpiAgeDelta', county.medianAge[cmpYear] - county.medianAge[refYear], 'ani');

  document.getElementById('kpiAgingVal').innerHTML = `${fmt2(county.agingIndex[cmpYear])}<small>la 100 tineri</small>`;
  setDelta('kpiAgingDelta', county.agingIndex[cmpYear] - county.agingIndex[refYear], '');

  document.getElementById('kpiTopDelta').textContent = `Top după ponderea 65+ în ${cmpYear}`;
}

function renderPins(rows){
  const g = document.getElementById('mapPins');
  g.innerHTML = rows.map(c => {
    const dx = c.x > 400 ? -12 : 18;
    const dy = c.y < 130 ? -12 : 4;
    const anchor = c.x > 400 ? 'end' : 'start';
    return `
      <g class="map-pin ${c.id===selectedId?'active':''}" data-id="${c.id}" transform="translate(${c.x} ${c.y})" onclick="selectCommune('${c.id}')">
        <circle class="pin-halo" r="23" fill="${colorFor(c)}" opacity=".18"></circle>
        <circle class="pin-core" r="15" fill="${colorFor(c)}" stroke="white" stroke-width="2.5"></circle>
        <text class="pin-rank" text-anchor="middle" y="3.4" font-size="10" font-weight="600" fill="white">${c.rank}</text>
        <text class="pin-label" x="${dx}" y="${dy}" text-anchor="${anchor}" font-size="10.5" font-weight="600" fill="#18181b" paint-order="stroke" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round">${c.name}</text>
      </g>`;
  }).join('');
}

function visibleCommunes(rows){
  let items = rows;
  if(activeFilter === 'high') items = items.filter(c => c.current >= 39);
  if(activeFilter === 'fast') items = items.filter(c => c.delta >= 10);
  if(searchQuery.trim()){
    const q = normalizeText(searchQuery.trim());
    items = items.filter(c => normalizeText(c.name).includes(q));
  }
  return items;
}

function renderList(rows, items){
  const list = document.getElementById('communeList');
  list.innerHTML = items.length
    ? items.map(c => {
      const trendCls = c.delta > 0 ? 'trend-up' : c.delta < 0 ? 'trend-down' : 'trend-flat';
      const qualifier = c.rank === 1 ? 'vârf județean' : (c.delta >= 10 ? 'creștere rapidă' : 'rural');
      return `
    <button class="commune-row ${c.id===selectedId?'active':''} ${c.cls}" type="button" data-id="${c.id}" onclick="selectCommune('${c.id}')">
      <span class="rank">${c.rank}</span>
      <span>
        <span class="commune-name">${c.name}</span>
        <span class="commune-meta">${qualifier} <span class="${trendCls}">${fmtSigned1(c.delta)} pp</span></span>
        <span class="bar-track"><span class="bar-fill" style="width:${Math.max(8,(c.current/42)*100)}%"></span></span>
      </span>
      <span class="commune-val"><strong>${fmt1(c.current)}%</strong><span>65+ în ${cmpYear}</span></span>
    </button>`;
    }).join('')
    : `<div class="empty-state">Nicio comună nu corespunde filtrelor selectate.</div>`;
  document.querySelectorAll('#mapPins .map-pin').forEach(el => {
    const isVisible = items.some(x => x.id === el.dataset.id);
    el.style.opacity = isVisible ? 1 : .22;
    el.style.pointerEvents = isVisible ? 'auto' : 'none';
  });
  document.querySelectorAll('#filterPills .pill').forEach(p => p.classList.toggle('active', p.dataset.filter === activeFilter));
}

function renderDetail(rows){
  const c = rows.find(x => x.id === selectedId) || rows[0];
  const priority = c.rank === 1 ? 'Prioritate 1' : (c.delta >= 10 ? 'Prioritate mobilă' : 'În top 6');
  const recNote = c.delta >= 10
    ? 'Creșterea accelerată a ponderii 65+ o face candidată pentru o echipă mobilă care să preia și vizitele la domiciliu.'
    : 'Ponderea ridicată a vârstnicilor susține intervenții de proximitate pentru monitorizare și sprijin la domiciliu.';

  let intervalText;
  if(refYear === cmpYear){
    intervalText = `În ${cmpYear}, ponderea populației de 65+ ani este de ${fmt1(c.current)}%.`;
  } else if(c.delta > 0){
    intervalText = `Între ${refYear} și ${cmpYear}, ponderea 65+ a crescut cu ${fmt1(c.delta)} pp (de la ${fmt1(c.base)}% la ${fmt1(c.current)}%).`;
  } else if(c.delta < 0){
    intervalText = `Între ${refYear} și ${cmpYear}, ponderea 65+ a scăzut cu ${fmt1(Math.abs(c.delta))} pp (de la ${fmt1(c.base)}% la ${fmt1(c.current)}%).`;
  } else {
    intervalText = `Între ${refYear} și ${cmpYear}, ponderea 65+ a rămas constantă (${fmt1(c.current)}%).`;
  }

  const deltaColor = c.delta > 0 ? 'hsl(var(--chart-4))' : c.delta < 0 ? 'hsl(var(--chart-1))' : 'hsl(var(--muted-foreground))';
  const deltaLabel = refYear === cmpYear ? `Evoluție ${cmpYear}` : `Variație ${refYear} → ${cmpYear}`;

  document.getElementById('detailCard').innerHTML = `
    <div class="detail-top">
      <div class="detail-name">
        <div class="detail-avatar">${c.rank}</div>
        <div>
          <h2>${c.name}</h2>
          <p>Comună rurală · județul Vâlcea · ${c.rank === 1 ? 'vârf județean' : (c.delta >= 10 ? 'îmbătrânire accelerată' : 'prioritate ridicată')}</p>
        </div>
      </div>
      <span class="badge ${c.delta >= 10 ? 'badge-coral' : 'badge-teal'}">${priority}</span>
    </div>
    <div class="detail-stats">
      <div class="stat"><span>Populație 65+ · ${cmpYear}</span><strong>${fmt1(c.current)}<small>%</small></strong></div>
      <div class="stat"><span>Populație 65+ · ${refYear}</span><strong>${fmt1(c.base)}<small>%</small></strong></div>
      <div class="stat"><span>${deltaLabel}</span><strong style="color:${deltaColor}">${fmtSigned1(c.delta)}<small> pp</small></strong></div>
      <div class="stat"><span>Loc în top județean</span><strong>#${c.rank}<small> din 89</small></strong></div>
    </div>
    <div class="insight">
      <div class="insight-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0-4 10.5V17h8v-3.5A6 6 0 0 0 12 3Z"/><path d="M9.5 20h5"/></svg></div>
      <p><b>${c.note}</b> ${intervalText} ${recNote}</p>
    </div>
    <p class="rec-title">Direcții de intervenție · ipoteze de lucru</p>
    <div class="rec-grid">
      <div class="rec-card">
        <div class="rec-ico coral"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s-7-4.3-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.7-7 10-7 10Z"/><path d="M12 9v4M10 11h4"/></svg></div>
        <strong>Echipă mobilă la domiciliu</strong>
        <span>Vizite periodice pentru vârstnicii singuri sau cu mobilitate redusă.</span>
      </div>
      <div class="rec-card">
        <div class="rec-ico blue"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="6" width="18" height="12" rx="3"/><path d="M7 17v2M17 17v2M7 9h10M7 13h4"/></svg></div>
        <strong>Transport sanitar programat</strong>
        <span>Curse planificate către medicul de familie / spitalul din Râmnicu Vâlcea.</span>
      </div>
      <div class="rec-card">
        <div class="rec-ico teal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19V8l8-4 8 4v11"/><path d="M9 19v-5h6v5M12 9v3M10.5 10.5h3"/></svg></div>
        <strong>Centru de zi &amp; telemedicină</strong>
        <span>Punct de sprijin local și consultații la distanță cu specialiști.</span>
      </div>
    </div>
    <div class="detail-actions">
      <button class="btn btn-primary" type="button">Adaugă la planul de intervenție</button>
      <button class="btn btn-secondary" type="button">Simulează proiecție</button>
      <button class="btn btn-ghost" type="button">Export fișă comună</button>
    </div>`;
}

function renderCompare(rows){
  const list = document.getElementById('compareList');
  const max = Math.max(42, ...rows.map(c => Math.max(c.base, c.current)));
  list.innerHTML = rows.map(c => `
    <div class="cmp-row">
      <span class="cmp-name">${c.name}</span>
      <span class="cmp-bars">
        <span class="cmp-track"><span class="cmp-fill base" style="width:${Math.max(6,(c.base/max)*100)}%"></span></span>
        <span class="cmp-track"><span class="cmp-fill current" style="width:${Math.max(6,(c.current/max)*100)}%"></span></span>
      </span>
      <span class="cmp-val">${fmt1(c.current)}%<small>${fmtSigned1(c.delta)} pp</small></span>
    </div>`).join('');

  const byDelta = [...rows].sort((a, b) => b.delta - a.delta);
  const top = byDelta.slice(0, 3);
  const lead = top[0];
  const word = lead.delta > 0 ? 'Creșterea cea mai accentuată' : lead.delta < 0 ? 'Scăderea cea mai accentuată' : 'Modificarea cea mai mare';
  let foot;
  if(refYear === cmpYear){
    foot = `Nu există variație: se compară același an (${cmpYear}). Alege un an de referință diferit pentru a vedea evoluția.`;
  } else if(top.length >= 3){
    foot = `${word}: <b>${lead.name} (${fmtSigned1(lead.delta)} pp)</b>, urmată de ${top[1].name} (${fmtSigned1(top[1].delta)} pp) și ${top[2].name} (${fmtSigned1(top[2].delta)} pp).`;
  } else if(top.length === 2){
    foot = `${word}: <b>${lead.name} (${fmtSigned1(lead.delta)} pp)</b>, urmată de ${top[1].name} (${fmtSigned1(top[1].delta)} pp).`;
  } else {
    foot = `${word}: <b>${lead.name} (${fmtSigned1(lead.delta)} pp)</b>.`;
  }
  document.getElementById('compareFoot').innerHTML = foot;
}

function renderAll(){
  const rows = getRows();
  const items = visibleCommunes(rows);
  if(items.length && !items.some(c => c.id === selectedId)) selectedId = items[0].id;
  renderTexts();
  renderKpis();
  renderPins(rows);
  renderList(rows, items);
  renderDetail(rows);
  renderCompare(rows);
}

function selectCommune(id){
  selectedId = id;
  renderAll();
}

function initYearSelects(){
  const yearFrom = document.getElementById('yearFrom');
  const yearTo = document.getElementById('yearTo');
  if(!yearFrom || !yearTo) return;
  /* opțiunile existente sunt deja în HTML; se adaugă doar anii noi din date */
  [yearFrom, yearTo].forEach(sel => {
    years.forEach(y => {
      if(!Array.from(sel.options).some(o => o.value === String(y))) sel.add(new Option(String(y), String(y)));
    });
  });
  refYear = Number(yearFrom.value) || years[0];
  cmpYear = Number(yearTo.value) || years[years.length - 1];
  yearFrom.addEventListener('change', () => { refYear = Number(yearFrom.value); renderAll(); });
  yearTo.addEventListener('change', () => { cmpYear = Number(yearTo.value); renderAll(); });
}

document.querySelectorAll('#filterPills .pill').forEach(btn => {
  btn.addEventListener('click', () => {
    activeFilter = btn.dataset.filter;
    renderAll();
  });
});

const searchInput = document.getElementById('searchInput');
if(searchInput){
  searchInput.addEventListener('input', () => {
    searchQuery = searchInput.value;
    renderAll();
  });
}

function activateNav(btn){
  document.querySelectorAll('.nav-item').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
}

// Sidebar restrângere / deschidere
const appEl = document.querySelector('.app');
const sidebarToggle = document.getElementById('sidebarToggle');
if(appEl && sidebarToggle){
  sidebarToggle.addEventListener('click', () => {
    const collapsed = appEl.classList.toggle('sidebar-collapsed');
    sidebarToggle.setAttribute('aria-expanded', String(!collapsed));
    sidebarToggle.setAttribute('aria-label', collapsed ? 'Deschide meniul' : 'Restrânge meniul');
  });
}

// Inițializare: HTML-ul conține deja starea implicită, deci nu se randează din nou la încărcare
initYearSelects();

// Expune funcțiile necesare în fereastră pentru onclick-uri inline din HTML
window.selectCommune = selectCommune;
window.activateNav = activateNav;
