// Google Maps search-results extractor for the California no-website list.
// Run on a https://www.google.com/maps/search/<query>+in+<city>,+CA page (built-in browser, javascript_tool).
// Scrolls the results list to the end, then returns ONE LINE PER RESULT WITH NO WEBSITE BUTTON:
//   name|rating|reviews|category|address|phone|place_id
// Paste the returned text into a file and feed it to tools/leads/ca/add_leads.py.
// It reads only what the page shows; it clicks nothing and sends nothing.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 30 && !document.querySelector('[role=feed]'); i++) await sleep(500);
  const feed = document.querySelector('[role=feed]');
  if (!feed) return 'NO_FEED ' + (document.querySelector('h1')?.innerText || document.title);
  let last = 0;
  for (let i = 0; i < 25; i++) {
    feed.scrollTop = feed.scrollHeight;
    await sleep(1300);
    const n = feed.querySelectorAll('div.Nv2PK').length;
    if (/end of the list/i.test(feed.innerText) || (n === last && i > 3)) break;
    last = n;
  }
  const clean = s => (s || '').replace(/[|\n]+/g, ' ').replace(/\s+/g, ' ').trim();
  const out = [];
  for (const c of feed.querySelectorAll('div.Nv2PK')) {
    const a = c.querySelector('a.hfpxzc');
    if (!a) continue;
    if (c.querySelector('a[data-value="Website"], a[aria-label*="Website" i]')) continue;
    const pid = (a.href.match(/!19s(ChIJ[^!?&]+)/) || [])[1] || '';
    const rating = c.querySelector('span.MW4etd')?.innerText || '';
    const reviews = (c.querySelector('span.UY7F9')?.innerText || '').replace(/\D/g, '');
    const phone = c.querySelector('span.UsdlK')?.innerText || '';
    // the first info line reads "Category · <icon> · Address"
    const info = [...c.querySelectorAll('.W4Efsd .W4Efsd')].map(e => e.innerText)[0] || '';
    const parts = info.split('·').map(x => clean(x)).filter(Boolean);
    const category = parts[0] || '';
    const address = parts.slice(1).find(x => /\d|St|Ave|Blvd|Rd|Dr|Hwy/.test(x)) || '';
    if (/permanently closed/i.test(c.innerText)) continue;
    out.push([clean(a.ariaLabel), rating, reviews, category, address, clean(phone), pid].join('|'));
  }
  return out.length ? out.join('\n') : 'NONE';
})()
