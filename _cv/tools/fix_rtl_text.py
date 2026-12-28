"""Make Arabic text in a Chrome-printed PDF extract in correct letter order.

Chrome wraps right-to-left runs in /ReversedChars and gives every shaped cluster
(ligatures such as lam-alef, letters carrying tashkeel) an /ActualText in logical
order. Extractors that honour /ReversedChars (poppler, MuPDF) then reverse the
letters inside each cluster, so words come out misspelled and cannot be searched.
This script stores those cluster texts reversed, and maps presentation-form glyphs
to plain letters in the ToUnicode maps. The visible page is not changed.
Usage: python3 fix_rtl_text.py in.pdf out.pdf
"""
import sys, re, unicodedata, pikepdf

TOK = re.compile(rb'/ReversedChars\s+BMC|/Span\s*<<\s*/ActualText\s*<([0-9A-Fa-f]+)>\s*>>\s*BDC|\bBDC\b|\bBMC\b|\bEMC\b')

def fix_stream(data):
    out, pos, stack, changed = [], 0, [], 0
    for m in TOK.finditer(data):
        t = m.group(0)
        if t.startswith(b'/ReversedChars'): stack.append('R')
        elif t.startswith(b'/Span'):
            stack.append('S')
            if 'R' in stack:
                s = bytes.fromhex(m.group(1).decode()).decode('utf-16')
                if len(s) > 1:
                    new = ('\ufeff' + s[::-1]).encode('utf-16-be').hex().upper().encode()
                    out.append(data[pos:m.start(1)]); out.append(new); pos = m.end(1); changed += 1
        elif t in (b'BDC', b'BMC'): stack.append('O')
        elif t == b'EMC' and stack: stack.pop()
    out.append(data[pos:])
    return b''.join(out), changed

def plain(hexs):
    s = bytes.fromhex(hexs).decode('utf-16-be'); o = ''
    for ch in s:
        c = ord(ch)
        if 0xFB50 <= c <= 0xFDFF or 0xFE70 <= c <= 0xFEFF:
            o += unicodedata.normalize('NFKC', ch).replace(' ', '')[::-1]
        else: o += ch
    return o.encode('utf-16-be').hex().upper()

def fix_cmap(t):
    def one(m): return f'<{m.group(1)}> <{plain(m.group(2))}>'
    def bfchar(m): return 'beginbfchar\n' + re.sub(r'<([0-9A-Fa-f]+)>\s+<([0-9A-Fa-f]+)>', one, m.group(1)) + 'endbfchar'
    t = re.sub(r'beginbfchar\n(.*?)endbfchar', bfchar, t, flags=re.S)
    def bfrange(m):
        L = []
        for a, b, c in re.findall(r'<([0-9A-Fa-f]+)>\s+<([0-9A-Fa-f]+)>\s+<([0-9A-Fa-f]+)>', m.group(1)):
            for i in range(int(b, 16) - int(a, 16) + 1):
                u = f'{int(c,16)+i:04X}' if len(c) == 4 else c
                L.append(f'<{int(a,16)+i:04X}> <{plain(u)}>')
        return ''.join(f'{len(L[i:i+100])} beginbfchar\n' + '\n'.join(L[i:i+100]) + '\nendbfchar\n' for i in range(0, len(L), 100))
    return re.sub(r'\d+ beginbfrange\n(.*?)endbfrange\n?', bfrange, t, flags=re.S)

def run(src, dst):
    pdf = pikepdf.open(src); n = 0
    for o in pdf.objects:
        if not isinstance(o, pikepdf.Stream): continue
        try: d = o.read_bytes()
        except Exception: continue
        if b'begincmap' in d:
            t = d.decode('latin1'); t2 = fix_cmap(t)
            if t2 != t: o.write(t2.encode('latin1'))
        elif b'/ReversedChars' in d:
            d2, c = fix_stream(d)
            if c: o.write(d2); n += c
    pdf.save(dst); return n

if __name__ == '__main__':
    print(run(sys.argv[1], sys.argv[2]), 'clusters corrected')
