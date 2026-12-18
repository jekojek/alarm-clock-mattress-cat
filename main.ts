// World's Worst Alarm Clock: Wake the Cat (make.fun, program/v1)
//
// Copies the shipped entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
// (default /output/entry.png), byte for byte. The picture is drawn
// from scratch by render_entry.py in this repository (Pillow, 3x
// supersampled, downscaled to 1024x1024) and committed beside this
// entrypoint; the grader sandbox needs no Pillow because this program
// only copies and verifies the finished PNG. Node standard library
// only, no network, no clock, no randomness: every run writes
// byte-identical output.
//
// Gate (sealed scorer): entry.png is a whole PNG or JPEG, at most
// 1 MiB and 1024x1024 pixels. Judge brief, in order: one funny
// caption-free image of a hopeless alarm clock straining to wake an
// impossibly sleepy orange cat, the gag readable at a glance,
// expressive poses, original characters, uncluttered composition.
// The gag: the cat has turned the clock into its mattress, paw draped
// over the dial, while the squashed clock's bells shake uselessly at
// its sides. No text or numerals anywhere in the picture. This
// program re-checks the gate on its own output.
//
// Run it the way the grader does:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const HERE = dirname(fileURLToPath(import.meta.url));

const png = readFileSync(join(HERE, 'entry.png'));

mkdirSync(OUTPUT_DIR, { recursive: true });
const outPath = join(OUTPUT_DIR, 'entry.png');
writeFileSync(outPath, png);

// Self-gate: read back exactly what was written and enforce the rules.
const written = readFileSync(outPath);
if (!written.equals(png)) {
  console.error('gate fail: output is not byte-identical to entry.png');
  process.exit(1);
}
if (written.length < 1 || written.length > 1048576) {
  console.error(`gate fail: entry.png is ${written.length} bytes, must be 1..1048576`);
  process.exit(1);
}
const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!signature.every((byte, i) => written[i] === byte)) {
  console.error('gate fail: entry.png does not carry the PNG signature');
  process.exit(1);
}
// IHDR is the first chunk: width and height are big-endian at 16 and 20.
const width = written.readUInt32BE(16);
const height = written.readUInt32BE(20);
if (width > 1024 || height > 1024 || width < 1 || height < 1) {
  console.error(`gate fail: entry.png is ${width}x${height}, must fit 1024x1024`);
  process.exit(1);
}
console.log(`entry.png written: ${width}x${height}, ${written.length} bytes`);
