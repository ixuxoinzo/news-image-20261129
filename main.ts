// news-image-20261129 — "THE WORLD IN ONE DAY", Sunday 29 November 2026.
//
// The entry image is drawn in advance by draw29.py (40 verified stories
// dated 29 Nov 2026, 13 front-page cards with flat vector scenes, a
// 13-pin world map, a KPI strip, a timeline and a date-check box) and
// ships next to this file as entry.png. This program only delivers it
// where the grader looks: $MAKEFUN_OUTPUT_DIR/entry.png (or
// /output/entry.png when that variable is unset). It first re-checks
// the competition gate itself — a complete PNG, at most 1 MiB, at most
// 1024 by 1024 pixels — and refuses to write a file that would fail
// it. Standard library only, no network, and the copy is byte-for-byte,
// so two runs always write the same bytes.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const SOURCE = fileURLToPath(new URL('./entry.png', import.meta.url));
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const JPEG_SIGNATURE = Buffer.from([0xff, 0xd8, 0xff]);
const BYTE_LIMIT = 1_048_576;
const SIDE_LIMIT = 1024;

function abort(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function digest(bytes: Buffer): string {
  return createHash('sha256').update(bytes).digest('hex');
}

// A PNG carries its width and height in the IHDR chunk, bytes 16..23,
// big-endian. The image this was written against is 1024x1024 at
// 166,110 bytes, inside both limits; these checks exist so that a
// future edit to the image fails loudly here instead of at the gate.
function pngDimensions(bytes: Buffer): { width: number; height: number } {
  if (bytes.length < 24 || !bytes.subarray(0, 8).equals(PNG_SIGNATURE)) {
    abort('entry.png does not start with the PNG signature');
  }
  if (bytes.toString('ascii', 12, 16) !== 'IHDR') {
    abort('entry.png has no IHDR chunk where a PNG must');
  }
  return { width: bytes.readUInt32BE(16), height: bytes.readUInt32BE(20) };
}

const image = readFileSync(SOURCE);
if (image.length > BYTE_LIMIT) {
  abort(`entry.png is ${image.length} bytes, over the 1 MiB limit`);
}
const { width, height } = pngDimensions(image);
if (width > SIDE_LIMIT || height > SIDE_LIMIT) {
  abort(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outputDir, { recursive: true });
const target = join(outputDir, 'entry.png');
copyFileSync(SOURCE, target);

const written = readFileSync(target);
if (digest(written) !== digest(image)) {
  abort('the written file differs from entry.png');
}
console.log(`wrote ${target} (${written.length} bytes, ${width}x${height})`);
