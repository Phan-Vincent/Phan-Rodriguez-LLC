// Research several businesses from one Google Maps results page without reloading it (built-in browser, javascript_tool).
// Open https://www.google.com/maps/search/<query>+in+<city>,+CA first, set NAMES to exact listing names, then run.
// For each name it opens the listing from the results list, reads the overview, opens the Reviews tab, reads the topic
// chips and the first reviews, and goes back to the list. Reading and tab clicks only. Returns compact JSON.
const NAMES = ["Vilchez Auto Care"];
await (async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const q = s => [...document.querySelectorAll(s)];
  const feed = () => document.querySelector('[role=feed]');
  for (let i = 0; i < 30 && !feed(); i++) await sleep(500);
  const res = [];
  for (const name of NAMES) {
    let link;
    for (let i = 0; i < 12 && !(link = q('a.hfpxzc').find(a => a.getAttribute('aria-label') === name)); i++) {
      feed().scrollTop = feed().scrollHeight; await sleep(1000);
    }
    if (!link) { res.push({ name, error: 'not in list' }); continue; }
    link.click();
    for (let i = 0; i < 30 && !q('h1').some(h => h.textContent.trim() === name); i++) await sleep(300);
    await sleep(900);
    const item = id => q(`[data-item-id^="${id}"]`).map(e => (e.getAttribute('aria-label') || '').replace(/^[A-Za-z ]+: /, '').trim())[0] || '';
    const o = {
      name, category: q('button.DkEaL').map(e => e.innerText)[0] || '', address: item('address'),
      phone: q('[data-item-id^="phone:tel:"]').map(e => e.getAttribute('data-item-id').slice(10))[0] || '',
      website: q('a[data-item-id="authority"]').map(e => e.href)[0] || '',
      closed: (/Permanently closed|Temporarily closed/.exec(q('[role=main]').map(m => m.innerText).join(' ')) || [])[0] || '',
      hours: q('[role=main] table tr').map(r => r.innerText.replace(/\s+/g, ' ').trim()).filter(t => /day/.test(t)).slice(0, 7).map(t => t.replace(/^(\w{3})\w*day/, '$1 ')),
    };
    const tab = q('button[role=tab]').find(b => /reviews/i.test(b.getAttribute('aria-label') || b.innerText));
    if (tab) {
      tab.click();
      for (let i = 0; i < 20 && !q('.jftiEf').length; i++) await sleep(400);
      await sleep(700);
      o.topics = q('button[role=radio][aria-label]').map(b => b.getAttribute('aria-label')).filter(t => /mentioned/i.test(t)).slice(0, 10)
        .map(t => t.replace(/, mentioned in (\d+) reviews?/i, ' $1'));
      o.reviews = q('.jftiEf').slice(0, 6).map(r => (r.querySelector('.d4r55')?.innerText || '').split(' ')[0] + ': ' +
        (r.querySelector('.wiI7pd')?.innerText || '').replace(/\s+/g, ' ').slice(0, 160)).filter(t => t.length > 12);
    }
    res.push(o);
    const back = q('button[aria-label="Back"]')[0];
    if (back) { back.click(); await sleep(1500); }
  }
  return JSON.stringify(res);
})()
