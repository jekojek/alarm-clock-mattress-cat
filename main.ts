// World's Worst Alarm Clock — make.fun program/v1 entrypoint.
// The shipped entry.png shows the hopeless clock turned into a
// mattress by the cat it was supposed to wake. This program
// copies that picture byte for byte and verifies the copy.
// Deterministic: no network, no clock, no randomness.
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const HERE = dirname(fileURLToPath(import.meta.url));

function fail(message: string): never {
  console.error(`gate fail: ${message}`);
  process.exit(1);
}

const png = readFileSync(join(HERE, 'entry.png'));
if (png.length < 1 || png.length > 1048576) {
  fail(`entry.png is ${png.length} bytes, must be 1..1048576`);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
const outPath = join(OUTPUT_DIR, 'entry.png');
writeFileSync(outPath, png);

// Read back exactly what was written and enforce the gate on it.
const written = readFileSync(outPath);
if (!written.equals(png)) fail('output is not byte-identical to entry.png');
const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!signature.every((byte, i) => written[i] === byte)) {
  fail('entry.png does not carry the PNG signature');
}
// IHDR is the first chunk: width and height are big-endian at 16 and 20.
const width = written.readUInt32BE(16);
const height = written.readUInt32BE(20);
if (width < 1 || width > 1024) fail(`entry.png width ${width} must fit 1024`);
if (height < 1 || height > 1024) fail(`entry.png height ${height} must fit 1024`);
// Extra guard: the picture must stay square for the brief.
if (width !== height) fail(`entry.png is ${width}x${height}, must be square`);
console.log(`entry.png written: ${width}x${height}, ${written.length} bytes`);
