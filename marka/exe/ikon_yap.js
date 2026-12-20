// Strategum.exe simgesi: siyah zemin + magenta neon S işareti (marka geometrisi: eşkenar dörtgen, iki yaylı S, gözlem noktası)
const { chromium } = require('playwright'); const fs = require('fs');
const S = 'M313 146 A70 70 0 1 0 256 256 A70 70 0 1 1 199 366';
function svg(boyut) {
  const kucuk = boyut <= 32;
  const kal = kucuk ? 58 : 46, cer = kucuk ? 18 : 10;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="${boyut}" height="${boyut}">
  <defs>
    <radialGradient id="zemin" cx="50%" cy="42%" r="70%"><stop offset="0" stop-color="#1A0516"/><stop offset=".55" stop-color="#0A0609"/><stop offset="1" stop-color="#040304"/></radialGradient>
    <linearGradient id="mag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF5CF0"/><stop offset=".5" stop-color="#FF1FB4"/><stop offset="1" stop-color="#C40088"/></linearGradient>
    <linearGradient id="cer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF4FD8"/><stop offset="1" stop-color="#7A0A63"/></linearGradient>
    <filter id="isik" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="isik2" x="-200%" y="-200%" width="500%" height="500%"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <rect width="512" height="512" rx="${kucuk ? 96 : 112}" fill="url(#zemin)"/>
  ${kucuk ? '' : '<rect x="3" y="3" width="506" height="506" rx="110" fill="none" stroke="#FF2BC8" stroke-opacity=".22" stroke-width="3"/>'}
  <path d="M256 ${kucuk ? 52 : 58} L${kucuk ? 460 : 454} 256 L256 ${kucuk ? 460 : 454} L${kucuk ? 52 : 58} 256 Z" fill="none" stroke="url(#cer)" stroke-width="${cer}" stroke-linejoin="miter" opacity="${kucuk ? .85 : .7}"/>
  <path d="${S}" fill="none" stroke="url(#mag)" stroke-width="${kal}" stroke-linecap="butt" ${kucuk ? '' : 'filter="url(#isik)"'}/>
  <circle cx="380" cy="256" r="${kucuk ? 26 : 17}" fill="#FFE3FA" ${kucuk ? 'fill="#FF7BEA"' : 'filter="url(#isik2)"'}/>
</svg>`;
}
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const n of [16, 20, 24, 32, 40, 48, 64, 96, 128, 256, 512]) {
    fs.writeFileSync(`ikon-${n}.svg`, svg(n));
    await p.setViewportSize({ width: n, height: n });
    await p.setContent(`<html><body style="margin:0;background:transparent">${svg(n)}</body></html>`);
    await p.locator('svg').screenshot({ path: `ikon-${n}.png`, omitBackground: true });
  }
  await b.close();
})();
