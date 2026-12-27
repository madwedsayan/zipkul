// Builds assets/world-dots.svg (a dotted world map) from Natural Earth data (public domain) via the world-atlas package.
// Run from a folder where `npm i world-atlas topojson-client d3-geo` has been done:
//   node make-world-map.mjs /path/to/zipkul
import fs from "node:fs";
import path from "node:path";
import { feature } from "topojson-client";
import { geoEquirectangular, geoContains } from "d3-geo";

const out = process.argv[2];
const topo = JSON.parse(fs.readFileSync("node_modules/world-atlas/land-110m.json", "utf8"));
const land = feature(topo, topo.objects.land);

const W = 1000, H = 500;
const proj = geoEquirectangular().scale(W / (2 * Math.PI)).translate([W / 2, H / 2]);
const STEP = 9;
let dots = "";
let n = 0;
for (let y = STEP; y < H - STEP * 2; y += STEP) {
  const row = Math.round(y / STEP);
  for (let x = STEP + (row % 2 ? STEP / 2 : 0); x < W - STEP; x += STEP) {
    const ll = proj.invert([x, y]);
    if (ll[1] < -58 || ll[1] > 80) continue;
    if (geoContains(land, ll)) { dots += `<circle cx="${x}" cy="${y}" r="2.1"/>`; n++; }
  }
}
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" fill="#C9CBE0" role="presentation">${dots}</svg>`;
fs.writeFileSync(path.join(out, "assets/world-dots.svg"), svg);

const pts = {
  india: [80.95, 26.85], northAmerica: [-98, 40], europe: [10, 50], middleEast: [49, 25],
  eastAsia: [115, 34], australia: [134, -26], southAmerica: [-58, -15], africa: [20, 2],
};
const px = {};
for (const [k, v] of Object.entries(pts)) { const [x, y] = proj(v); px[k] = [+(x / W * 100).toFixed(2), +(y / H * 100).toFixed(2)]; }
fs.writeFileSync(path.join(out, "assets/world-pins.json"), JSON.stringify(px));
console.log("dots", n, "bytes", svg.length, px);
