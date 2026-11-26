// Entry point for the 25 November 2026 news image.
//
// What this program does at grade time: it takes the entry.png that is
// already committed in this repository and places an exact copy of it
// in the grader's output directory. That is all it does. It draws
// nothing, runs nothing, reads no network and needs no extra package:
//
//   - render.py (kept in this repo) is the generator that produced the
//     committed PNG on the author's machine. It is NOT executed here,
//     because the grading sandbox may not have Pillow installed and its
//     source directory is read-only, so a render step would fail there.
//   - The bytes that reach the judge are therefore the committed bytes,
//     unchanged: this step checks the PNG header, its 1024x1024 size and
//     a sane file size, copies it, then re-reads the copy and refuses to
//     finish unless the copy matches the committed file byte for byte.
//
// Run it locally the same way the grader does:
//   MAKEFUN_OUTPUT_DIR=out node main.ts
import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const committed = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outDir, "entry.png");

function die(message: string): never {
  console.error("FAIL: " + message);
  process.exit(1);
}

if (!existsSync(committed)) {
  die("entry.png is missing from the entry");
}
const bytes = readFileSync(committed);
if (bytes.subarray(0, 8).toString("hex") !== "89504e470d0a1a0a") {
  die("entry.png does not start with a PNG signature");
}
const w = bytes.readUInt32BE(16);
const h = bytes.readUInt32BE(20);
if (w !== 1024 || h !== 1024) {
  die("entry.png is " + w + "x" + h + ", expected 1024x1024");
}
if (bytes.length < 50_000) {
  die("entry.png is suspiciously small: " + bytes.length + " bytes");
}
if (bytes.length > 1_048_576) {
  die("entry.png is over the 1 MiB limit: " + bytes.length + " bytes");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(committed, destination);
const placed = readFileSync(destination);
if (!placed.equals(bytes)) {
  die("the copy in the output directory differs from entry.png");
}
console.log("OK: entry.png " + w + "x" + h + ", " + bytes.length + " bytes -> " + destination);
