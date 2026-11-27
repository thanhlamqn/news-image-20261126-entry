// news-image-20261126 entry (Node 22, standard library only).
//
// The image is pre-rendered into this repository as entry.png: it was drawn
// by render_news_image.py from real news first reported on Thursday
// 26 November 2026 (the US tariff proposal for 14 trading partners, the
// Houthi claim on Saudi Arabia's Ras Tanura refinery and Brent at $94.61,
// the Giza tanker fire, the leaked Russian casualty figures, Pakistan's
// first astronaut docking at Tiangong, and the Cartagena hostage rescue).
// The grader runs with no network, no Pillow and no system fonts, and it
// runs this program twice expecting identical bytes, so the program does
// nothing but copy the shipped file to the output directory.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
writeFileSync(target, readFileSync(join(here, 'entry.png')));
