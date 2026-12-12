const fs = require("fs");
const path = require("path");
const root = process.cwd();
const out = path.join(root, "dist");
fs.rmSync(out, { recursive: true, force: true });
fs.mkdirSync(out, { recursive: true });
for (const item of ["index.html", "style.css", "app.js", "public", "library"]) {
  const from = path.join(root, item);
  const to = path.join(out, item);
  if (fs.existsSync(from)) fs.cpSync(from, to, { recursive: true });
}
console.log("Static UI built into dist/");
