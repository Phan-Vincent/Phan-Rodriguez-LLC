// Read one Google Maps listing for the California list (built-in browser, javascript_tool, on a
// https://www.google.com/maps/place/?q=place_id:<id> page). Reads the overview, then opens the Reviews tab
// (plus its "More" links) and reads the topic chips and the first reviews. Returns compact JSON.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const q = s => [...document.querySelectorAll(s)];
  // Dec 14 (late): listings stopped using an <h1>; wait for the Overview tab or the category button instead.
  const ready = () => q('h1').length || q('button[role=tab][aria-label^="Overview of "]').length || q('button.DkEaL').length;
  for (let i = 0; i < 30 && !ready(); i++) await sleep(500);
  await sleep(800);
  const main = document.querySelector('[role=main]');
  const item = id => q(`[data-item-id^="${id}"]`).map(e => (e.getAttribute('aria-label') || '').replace(/^[A-Za-z ]+: /, '').trim())[0] || '';
  const out = {
    name: q('h1').map(h => h.textContent.trim()).join(' / ') ||
      q('button[role=tab][aria-label^="Overview of "]').map(b => b.getAttribute('aria-label').slice(12))[0] || '',
    category: q('button.DkEaL').map(e => e.innerText)[0] || '',
    rating: q('div.F7nice').map(e => e.innerText.replace(/\s+/g, ' '))[0] || '',
    address: item('address'),
    phone: (q('[data-item-id^="phone:tel:"]').map(e => e.getAttribute('data-item-id').slice(10))[0]) || '',
    website: q('a[data-item-id="authority"]').map(e => e.href)[0] || '',
    closed: (/Permanently closed|Temporarily closed/.exec(main?.innerText || document.body.innerText) || [])[0] || '',
    hours: q('table tr').map(r => r.innerText.replace(/\s+/g, ' ').trim()).filter(t => /day/.test(t)).slice(0, 7),
    about: q('[role=main] [aria-label^="Has "], [role=main] [aria-label^="Offers "], [role=main] [aria-label^="Serves "]').map(e => e.getAttribute('aria-label')).slice(0, 8),
  };
  const tab = q('button[role=tab]').find(b => /reviews/i.test(b.getAttribute('aria-label') || b.innerText));
  if (tab) {
    tab.click();
    for (let i = 0; i < 20 && !q('.jftiEf').length; i++) await sleep(400);
    // Dec 18: review cards often arrive before their text; wait for the text, then expand "More".
    for (let i = 0; i < 20 && !q('.jftiEf .wiI7pd').length; i++) await sleep(400);
    q('.jftiEf button.w8nwRe').forEach(b => b.click());
    await sleep(700);
    out.topics = q('button[role=radio][aria-label]').map(b => b.getAttribute('aria-label')).filter(t => /mentioned/i.test(t)).slice(0, 10)
      .map(t => t.replace(/, mentioned in (\d+) reviews?/i, ' ($1)'));
    out.reviews = q('.jftiEf').slice(0, 10).map(r => ({
      by: (r.querySelector('.d4r55')?.innerText || '').split(' ')[0],
      stars: (r.querySelector('.kvMYJc')?.getAttribute('aria-label') || '').replace(/\D/g, '').slice(0, 1),
      text: (r.querySelector('.wiI7pd')?.innerText || '').replace(/\s+/g, ' ').slice(0, 300),
    })).filter(r => r.text);
  }
  return JSON.stringify(out);
})()
