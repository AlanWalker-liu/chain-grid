// The Easiest Bounty in the World — entry program (Node 22, standard library only).
// The entry is one word, kept in ./entry.md beside this file. The program reads
// that word and writes it to <output>/entry.txt, where the gate scorer checks it
// (UTF-8 text, 1 to 280 characters, not only whitespace) and the judge reads it.
// It runs once and exits; no server, no network.
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const word = readFileSync(join(here, 'entry.md'), 'utf8').trim();
if (!word) throw new Error('entry.md is empty');
if (word.length > 280) throw new Error(`entry is ${word.length} characters, over the 280 cap`);

mkdirSync(out, { recursive: true });
writeFileSync(join(out, 'entry.txt'), word, 'utf8');
console.log(`wrote entry.txt (${word.length} chars): ${word}`);
