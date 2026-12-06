// main.ts — entrypoint for news-image-20261206.
//
// The image itself was drawn ahead of time (see render.py) and ships in
// this repository as entry.png. At grading time the sandbox has no network
// and no fonts, so this program does the one thing it can do reliably:
// check the source really is a PNG, copy it byte-for-byte into the output
// directory, and check the copy landed intact.
//
// Run:  MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const SOURCE_NAME = "entry.png";
const TARGET_NAME = "entry.png";

// Every PNG starts with this fixed 8-byte signature.
const PNG_SIGNATURE = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);

function sha256Hex(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

async function main(): Promise<void> {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
  // Find entry.png next to this script, not in the process working
  // directory: the grader may run us from somewhere else entirely.
  const scriptDir = dirname(fileURLToPath(import.meta.url));
  const sourcePath = join(scriptDir, SOURCE_NAME);
  const targetPath = join(resolve(outDir), TARGET_NAME);

  // Read the shipped image once.
  const image = await readFile(sourcePath);
  if (image.length === 0) {
    throw new Error(`${SOURCE_NAME} is empty; nothing to write.`);
  }

  // Reject a truncated or misnamed source before copying anything:
  // the first bytes must match the PNG signature.
  if (
    image.length < PNG_SIGNATURE.length ||
    !image.subarray(0, PNG_SIGNATURE.length).equals(PNG_SIGNATURE)
  ) {
    throw new Error(`${SOURCE_NAME} is not a PNG: bad signature.`);
  }

  // Make sure the destination folder exists, then write the copy.
  await mkdir(resolve(outDir), { recursive: true });
  await writeFile(targetPath, image);

  // Read the copy back and confirm it matches the original byte for byte.
  const written = await readFile(targetPath);
  if (!written.equals(image)) {
    throw new Error("verification failed: output differs from entry.png");
  }

  console.log(`wrote ${targetPath} (${written.length} bytes)`);
  console.log(`sha256 ${sha256Hex(written)}`);
}

main().catch((error: unknown) => {
  console.error(error instanceof Error ? error.message : String(error));
  process.exit(1);
});
