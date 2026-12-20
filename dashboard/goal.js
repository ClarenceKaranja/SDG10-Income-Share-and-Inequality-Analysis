/* SDG 10 dashboard. Every figure shown comes from data.js, which src/build.py writes. */
(function () {
  "use strict";
  const { el, lineChart, bars, countryList, guess, SHAPES, dates } = window.SDGKit;
  const D = window.SDG_DATA, H = D.head;
  const $ = (id) => document.getElementById(id);
  const pct = (v) => `${v.toFixed(1)}%`;
  const names = Object.fromEntries(Object.entries(D.regions).map(([k, r]) => [k, r.name]));

  guess({ shape: SHAPES.coin[0], size: SHAPES.coin[1], columns: 20, truth: H.kenya_top, near: 3,
    reveal: [`It was ${H.kenya_top} of 100.`, `The poorest 20 of every 100 people got ${H.kenya_low}.`] });

  /* Two countries */
  const first = $("first"), second = $("second");
  for (const s of [first, second]) countryList(s, D.countries, names, (id) => id in D.latest);
  function shares() {
    const ids = [...new Set([first.value, second.value])];
    $("says").replaceChildren(...ids.map((id) => { const [year, low, , top] = D.latest[id];
      return el("span", {}, el("b", {}, D.countries[id].name), ` (${year}): the richest tenth got ${pct(top)} of income and the poorest fifth got ${pct(low)}.`); }));
    const rows = [["Poorest fifth", (r) => r[1]], ["Middle three fifths", (r) => 100 - r[1] - r[2]], ["Richest fifth", (r) => r[2]], ["Richest tenth (part of the richest fifth)", (r) => r[3]]];
    bars($("shares"), { max: 100, rows: rows.map(([name, f]) => ({ name, values: ids.map((id, i) => ({ value: f(D.latest[id]), text: `${pct(f(D.latest[id]))} ${D.countries[id].name}`, colour: i ? "var(--c2)" : "var(--c1)" })) })) });
  }
  first.value = "KEN"; second.value = "ZAF";
  first.addEventListener("change", shares); second.addEventListener("change", shares); shares();

  /* One country over time */
  const country = $("country");
  countryList(country, D.countries, names, (id, c) => (c.s.top || []).length > 1);
  let chart;
  function lines() {
    const c = D.countries[country.value], years = c.s.top.map((v) => v[0]);
    const view = { series: [{ name: "Richest tenth", colour: "var(--c1)", values: c.s.top, dots: true }, { name: "Poorest fifth", colour: "var(--c2)", values: c.s.low, dots: true }], format: pct, tick: (t) => `${t}%`,
      from: Math.min(1990, ...years), to: 2025, max: Math.max(50, ...c.s.top.map((v) => v[1])), height: 320, label: `${c.name}: share of income for the richest tenth and the poorest fifth at each survey.` };
    if (chart) chart.update(view); else chart = lineChart($("lines"), view);
  }
  country.value = "KEN"; country.addEventListener("change", lines); lines();

  const ranked = Object.entries(D.latest).map(([id, r]) => ({ name: `${D.countries[id].name}, ${r[0]}`, v: r[3] })).sort((a, b) => b.v - a.v), max = ranked[0].v * 1.2;
  const list = (rows) => ({ max, rows: rows.map((r) => ({ name: r.name, values: [{ value: r.v, text: pct(r.v), colour: "var(--c1)" }] })) });
  bars($("most"), list(ranked.slice(0, 10))); bars($("least"), list(ranked.slice(-10).reverse()));

  $("dates").textContent = dates(D.sources);
})();
