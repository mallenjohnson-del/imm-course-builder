"""Build index.html (one self-contained file) from src/, data/, and assets/.
Usage (from the repository folder): python3 build.py
Then upload index.html (and any changed data/ files and version.json) to GitHub."""
import base64, json, pathlib, shutil, datetime
ROOT = pathlib.Path(__file__).resolve().parent
src = ROOT / 'src'
ver = json.loads((ROOT / 'version.json').read_text())
terms = json.loads((ROOT / 'data' / 'terms.json').read_text())
cat = json.loads((ROOT / 'data' / 'catalog.json').read_text())
templates = json.loads((ROOT / 'assets' / 'templates.json').read_text())
logo = 'data:image/png;base64,' + base64.b64encode((ROOT / 'assets' / 'imm_logo.png').read_bytes()).decode()
js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
html = (src / 'index.html').read_text()
parts = {
    '/*CSS*/': (src / 'app.css').read_text(),
    '/*JSZIP*/': (ROOT / 'assets' / 'jszip.min.js').read_text(),
    '/*VERSION*/': ver['version'],
    '/*BUILT*/': datetime.date.today().isoformat(),
    '/*TERMS*/': js(terms),
    '/*CATALOG*/': js(cat),
    '/*TEMPLATES*/': json.dumps(templates),
    '/*LOGO*/': logo,
    '/*CORE*/': (src / 'core.js').read_text(),
    '/*PROMPTS*/': (src / 'prompts.js').read_text(),
    '/*QUALITY*/': (src / 'quality.js').read_text(),
    '/*EXPORTS*/': (src / 'exports.js').read_text(),
    '/*CANVAS*/': (src / 'canvas.js').read_text(),
    '/*DATA*/': (src / 'data.js').read_text(),
    '/*WORKFLOW*/': (src / 'workflow.js').read_text(),
    '/*APP*/': (src / 'app.js').read_text(),
}
for k, v in parts.items():
    assert k in html, 'placeholder missing: ' + k
    html = html.replace(k, v)
(ROOT / 'index.html').write_text(html)
print(ROOT / 'index.html', round(len(html) / 1024), 'KB · version', ver['version'])
