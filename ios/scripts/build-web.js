const fs = require("fs");
const path = require("path");

const root = path.resolve(__dirname, "..");
const output = path.join(root, "www");
const files = [
  "airports.json",
  "icon-192.png",
  "icon-512.png",
  "index.html",
  "manifest.webmanifest",
  "privacy.html",
  "sw.js"
];

fs.rmSync(output, { recursive: true, force: true });
fs.mkdirSync(output, { recursive: true });

files.forEach((file) => {
  fs.copyFileSync(path.join(root, file), path.join(output, file));
});

console.log("Copied web assets to www/.");
