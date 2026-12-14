// Pexels search-page reader (built-in browser, javascript_tool) for picking photos that match a business.
// Open https://www.pexels.com/search/<terms>/ and run this expression with `await `. Returns up to 36 lines:
//   id|L or P (landscape/portrait)|alt text
// Drop ids already used anywhere in the repo (see docs/CALIFORNIA.md) before choosing two for a site.
(async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  for (let i = 0; i < 20 && document.querySelectorAll('a[href*="/photo/"]').length < 5; i++) await sleep(400);
  window.scrollTo(0, document.body.scrollHeight);
  await sleep(1500);
  return [...new Map([...document.querySelectorAll('a[href*="/photo/"]')].map(a => {
    const id = (a.href.match(/-(\d+)\/?$/) || [])[1];
    const img = a.querySelector('img');
    const alt = (img?.alt || '').replace(/^Free /, '').replace(/ Stock Photo$/, '');
    const shape = img && img.naturalHeight > img.naturalWidth ? 'P' : 'L';
    return [id, id + '|' + shape + '|' + alt.slice(0, 48)];
  }).filter(x => x[0])).values()].slice(0, 36).join('\n');
})()
