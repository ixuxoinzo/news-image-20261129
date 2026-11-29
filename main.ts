// news-image-20261129 — "THE WORLD IN ONE DAY", Sunday 29 November 2026.
//
// The picture itself is painted ahead of time by draw29.py: forty
// stories that were checked to belong to 29 Nov 2026, thirteen
// front-page cards with flat vector scenes, a thirteen-pin world map,
// a strip of key figures, a timeline and a date-check box. That
// picture ships beside this file as entry.png. All this program does
// is hand the picture to the grader, in the place the grader looks:
// $MAKEFUN_OUTPUT_DIR/entry.png, or /output/entry.png when the
// variable is not set.
//
// Before copying it checks the picture against the competition gate
// itself — a real PNG, no more than 1 MiB, no side longer than
// 1024 px — so a bad image fails loudly here instead of at the gate.
// Only the standard library is used, nothing is fetched, and the copy
// is byte-for-byte, so running it twice writes the same bytes twice.
//
// Try it with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

// Where the picture lives: next to this script, whatever directory
// the grader runs it from.
const picturePath = fileURLToPath(new URL('./entry.png', import.meta.url));

// The eight bytes every PNG begins with.
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

// The competition gate, in bytes and pixels.
const maxBytes = 1_048_576;
const maxSide = 1024;

function fail(reason: string): never {
  console.error(`error: ${reason}`);
  process.exit(1);
}

function sha256Hex(data: Buffer): string {
  return createHash('sha256').update(data).digest('hex');
}

// Width and height live in the IHDR chunk, bytes 16 to 23, most
// significant byte first. The picture this was written against is
// 1024 by 1024 at 166,110 bytes, comfortably inside both limits;
// these guards are here so a later edit to the picture complains
// here instead of silently failing the gate.
function measurePng(data: Buffer): { w: number; h: number } {
  if (data.length < 24) {
    fail('entry.png is too short to be a PNG');
  }
  if (!data.subarray(0, 8).equals(pngMagic)) {
    fail('entry.png does not begin with the PNG signature');
  }
  if (data.toString('ascii', 12, 16) !== 'IHDR') {
    fail('entry.png has no IHDR chunk where a PNG must');
  }
  return { w: data.readUInt32BE(16), h: data.readUInt32BE(20) };
}

const picture = readFileSync(picturePath);

if (picture.length > maxBytes) {
  fail(`entry.png is ${picture.length} bytes, over the 1 MiB limit`);
}

const size = measurePng(picture);
if (size.w > maxSide || size.h > maxSide) {
  fail(`entry.png is ${size.w}x${size.h}, over the 1024x1024 limit`);
}

const destinationDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(destinationDir, { recursive: true });
const destination = join(destinationDir, 'entry.png');
copyFileSync(picturePath, destination);

// The copy must be identical, byte for byte — if it is not, say so
// instead of letting the grader find out.
const copied = readFileSync(destination);
if (sha256Hex(copied) !== sha256Hex(picture)) {
  fail('the written file differs from entry.png');
}

console.log(
  `wrote ${destination} (${copied.length} bytes, ${size.w}x${size.h})`,
);
