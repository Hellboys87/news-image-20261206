// main.ts — entrypoint for news-image-20261206.
//
// The image itself was drawn ahead of time (see render.py) and ships in
// this repository as entry.png. At grading time the sandbox has no network
// and no fonts, so this program does the one thing it can do reliably:
// copy that PNG byte-for-byte into the output directory and check the
// copy landed intact.
//
// Run:  MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdir, readFile, writeFile } from "node:fs/promises";
import { createHash } from "node:crypto";
import { join, resolve } from "node:path";

const SOURCE_NAME = "entry.png";
const TARGET_NAME = "entry.png";

function sha256Hex(bytes: Buffer): string {
  return createHash("sha256").update(bytes).digest("hex");
}

async function main(): Promise<void> {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR || "out";
  const sourcePath = resolve(SOURCE_NAME);
  const targetPath = join(resolve(outDir), TARGET_NAME);

  // Read the shipped image once.
  const image = await readFile(sourcePath);
  if (image.length === 0) {
    throw new Error(`${SOURCE_NAME} is empty; nothing to write.`);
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
