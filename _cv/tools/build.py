"""Build the three PDFs from the HTML sources in this folder's src/.
Needs Chrome, Chromium or Edge, and: pip install pikepdf
Usage: python3 tools/build.py [resume|cv|cv-ar ...]   (no argument builds all three)
"""
import os, shutil, subprocess, sys, pathlib, datetime, pikepdf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix_rtl_text import run as fix_rtl
ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = {
 'resume': ('resume.html', 'My_Resume.pdf', 'Mamdouh Alenezi, Ph.D. | Executive Resume', 'Mamdouh Alenezi', 'Executive Resume', 'en-US'),
 'cv':     ('cv.html', 'myCV.pdf', 'Mamdouh Alenezi, Ph.D. | Curriculum Vitae', 'Mamdouh Alenezi', 'Curriculum Vitae', 'en-US'),
 'cv-ar':  ('cv-ar.html', 'myCV-Arabic.pdf', 'السيرة الذاتية | أ.د. ممدوح العنزي', 'ممدوح العنزي', 'السيرة الذاتية', 'ar'),
}
def chrome():
    for c in ('google-chrome', 'chromium', 'chromium-browser', 'msedge', 'chrome'):
        if shutil.which(c): return shutil.which(c)
    for p in (r'C:\Program Files\Google\Chrome\Application\chrome.exe', r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
              '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'):
        if os.path.exists(p): return p
    sys.exit('Chrome, Chromium or Edge not found')
def build(key):
    src, out, title, author, subject, lang = DOCS[key]
    outdir = ROOT / 'out'; outdir.mkdir(exist_ok=True)
    tmp = outdir / ('_' + out); dst = outdir / out
    subprocess.run([chrome(), '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                    '--virtual-time-budget=4000', f'--print-to-pdf={tmp}', (ROOT / 'src' / src).as_uri()],
                   check=True, capture_output=True)
    if lang == 'ar':
        tmp2 = outdir / ('__' + out); fix_rtl(str(tmp), str(tmp2)); tmp.unlink(); tmp = tmp2
    with pikepdf.open(tmp) as pdf:
        kw = ''
        import re
        m = re.search(r'name="keywords" content="([^"]*)"', (ROOT / 'src' / src).read_text(encoding='utf-8'))
        if m: kw = m.group(1)
        with pdf.open_metadata(set_pikepdf_as_editor=False) as meta:
            meta['dc:title'] = title; meta['dc:creator'] = [author]; meta['dc:description'] = subject
            meta['pdf:Keywords'] = kw; meta['dc:language'] = [lang]
        pdf.docinfo['/Title'] = title; pdf.docinfo['/Author'] = author; pdf.docinfo['/Subject'] = subject
        pdf.docinfo['/Keywords'] = kw
        for k in ('/Creator', '/Producer'):
            if k in pdf.docinfo: del pdf.docinfo[k]
        pdf.Root.Lang = lang
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        pdf.save(dst, linearize=True)
    tmp.unlink()
    print(out, len(pikepdf.open(dst).pages), 'pages')
for k in (sys.argv[1:] or DOCS): build(k)
