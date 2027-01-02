// Parse Mermaid diagrams, for the pilot's check V1 (studies/class-model/briefs/DR-needs-design.md, section 10).
// Usage: node method/mermaid_parse.mjs FILE...   each file one diagram's text; prints "<file>: <type>" or the error;
//        exits 1 if any fails to parse, 2 if the package isn't there.
// The package is mermaid 13.0.0 with jsdom, in the folder MERMAID_DIR names (`npm install mermaid@13.0.0 jsdom`).
import { createRequire } from 'module';
import { readFileSync } from 'fs';
import { pathToFileURL } from 'url';
const dir = process.env.MERMAID_DIR || '/home/user/tools/mermaid-13.0.0';
let mermaid;
try {
  const require = createRequire(`${dir}/package.json`);
  const { version } = JSON.parse(readFileSync(`${dir}/node_modules/mermaid/package.json`, 'utf8'));
  if (version !== '13.0.0') throw new Error(`mermaid ${version}, not 13.0.0`);
  const { JSDOM } = require('jsdom');
  const window = new JSDOM('').window;
  globalThis.window = window; globalThis.document = window.document;
  mermaid = (await import(pathToFileURL(require.resolve('mermaid')))).default;
} catch (e) { console.error(`mermaid_parse: no package in ${dir}: ${String(e.message).split('\n')[0]}`); process.exit(2); }
let bad = 0;
for (const f of process.argv.slice(2)) {
  try { console.log(`${f}: ${(await mermaid.parse(readFileSync(f, 'utf8'))).diagramType}`); }
  catch (e) { bad = 1; console.log(`${f}: ERROR ${String(e.message).split('\n')[0]}`); }
}
process.exit(bad);
