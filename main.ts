const fs = require('fs');
const path = require('path');

// The front page turns a day's world news into one broadsheet.
const source = path.join(__dirname, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
const destination = path.join(outDir, 'entry.png');

fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(source, destination);
