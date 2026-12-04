// Entry: copy the pre-rendered front page to /output/entry.png.
// The image is drawn at build time by draw.py (Pillow, from stories.json);
// this program only copies bytes, so two runs write identical output.
// No network, no clock, no randomness: the output is a byte copy of
// entry.png as committed in this repository.
import { chmodSync, copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const outFile = join(outDir, "entry.png");
copyFileSync(join(here, "entry.png"), outFile);
chmodSync(outFile, 0o644); // grader requires output files mode 0644
