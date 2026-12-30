import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const rootDir = path.resolve(__dirname, '../..');

const distIndex = path.join(rootDir, 'backend', 'static', 'dist', 'index.html');
const staticIndex = path.join(rootDir, 'backend', 'static', 'index.html');
const pagesIndex = path.join(rootDir, 'pages', 'index.html');
const distDir = path.join(rootDir, 'backend', 'static', 'dist');
const pagesDistDir = path.join(rootDir, 'pages', 'dist');
const manifestPath = path.join(distDir, '.vite', 'manifest.json');

console.log('[sync-dist] Syncing built distribution assets...');

if (!fs.existsSync(distIndex)) {
  console.error('[sync-dist] Error: dist/index.html not found at', distIndex);
  process.exit(1);
}

const htmlContent = fs.readFileSync(distIndex, 'utf-8');

// 1. Sync index.html to backend/static and pages
fs.writeFileSync(staticIndex, htmlContent, 'utf-8');
console.log('[sync-dist] Synced -> backend/static/index.html');

fs.writeFileSync(pagesIndex, htmlContent, 'utf-8');
console.log('[sync-dist] Synced -> pages/index.html');

// 2. Sync full dist folder to pages/dist
fs.cpSync(distDir, pagesDistDir, { recursive: true, force: true });
console.log('[sync-dist] Synced -> pages/dist/');

// 3. Resync every per-route static shell (pages/<route>/index.html) to the
//    fresh bundle hash. These are hand-authored prerendered SEO shells, not
//    rebuilt by vite, so unlike pages/index.html they never get the new
//    hash automatically — without this they silently rot and end up
//    pointing at a bundle the next run's orphan cleanup deletes.
let activeJs = null;
let activeCss = null;
if (fs.existsSync(manifestPath)) {
  try {
    const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf-8'));
    const entry = manifest['index.html'];
    if (entry) {
      activeJs = path.basename(entry.file);
      activeCss = (entry.css || [])[0] ? path.basename(entry.css[0]) : null;

      const pagesRootEntries = fs.readdirSync(path.join(rootDir, 'pages'), { withFileTypes: true });
      let resynced = 0;
      for (const dirent of pagesRootEntries) {
        if (!dirent.isDirectory() || dirent.name === 'dist') continue;
        const shellPath = path.join(rootDir, 'pages', dirent.name, 'index.html');
        if (!fs.existsSync(shellPath)) continue;
        let shellHtml = fs.readFileSync(shellPath, 'utf-8');
        const before = shellHtml;
        if (activeJs) shellHtml = shellHtml.replace(/\/dist\/assets\/main-[A-Za-z0-9_-]+\.js/g, `/dist/assets/${activeJs}`);
        if (activeCss) shellHtml = shellHtml.replace(/\/dist\/assets\/main-[A-Za-z0-9_-]+\.css/g, `/dist/assets/${activeCss}`);
        if (shellHtml !== before) {
          fs.writeFileSync(shellPath, shellHtml, 'utf-8');
          resynced++;
        }
      }
      console.log(`[sync-dist] Resynced bundle hash in ${resynced} static shell(s) under pages/*/index.html`);
    }
  } catch (err) {
    console.warn('[sync-dist] Shell resync warning:', err.message);
  }
}

// 4. Clean up orphaned bundles not in manifest.json
if (fs.existsSync(manifestPath)) {
  try {
    const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf-8'));
    const entry = manifest['index.html'];
    if (entry) {
      const activeFiles = new Set([
        path.basename(entry.file),
        ...(entry.css || []).map(c => path.basename(c)),
      ]);

      const cleanOrphans = (assetDir) => {
        if (!fs.existsSync(assetDir)) return;
        const files = fs.readdirSync(assetDir);
        for (const file of files) {
          if ((file.endsWith('.js') || file.endsWith('.css')) && file.startsWith('main-') && !activeFiles.has(file)) {
            const filePath = path.join(assetDir, file);
            fs.unlinkSync(filePath);
            console.log(`[sync-dist] Removed orphan bundle: ${file}`);
          }
        }
      };

      cleanOrphans(path.join(distDir, 'assets'));
      cleanOrphans(path.join(pagesDistDir, 'assets'));
    }
  } catch (err) {
    console.warn('[sync-dist] Manifest orphan cleanup warning:', err.message);
  }
}

fs.cpSync(path.join(distDir, 'scenes'), path.join(rootDir, 'pages', 'scenes'), { recursive: true });
console.log('[sync-dist] Complete: All landing & distribution files 100% in sync.');

