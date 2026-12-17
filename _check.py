import re, subprocess, tempfile, os
html = open(r'C:\Users\xy\Desktop\宿舍打卡\姓名标注工具.html', encoding='utf-8').read()
m = re.search(r'<script>(.*?)</script>', html, re.S)
js = m.group(1)
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
    f.write(js)
    p = f.name
node = os.environ.get('MIMO_NODE', 'node')
r = subprocess.run([node, '--check', p], capture_output=True, text=True)
print('SYNTAX:', 'OK' if r.returncode == 0 else r.stderr[:1000])
os.unlink(p)

ids = set(re.findall(r'id="([A-Za-z0-9_-]+)"', html))
refs = set(re.findall(r"""[$]\(\s*['"]#([A-Za-z0-9_-]+)""", js))
refs |= set(re.findall(r"""getElementById\(['"]([A-Za-z0-9_-]+)""", js))
refs |= set(re.findall(r'data-pop="([A-Za-z0-9_-]+)"', html))
missing = sorted(refs - ids)
print('MISSING IDS:', missing if missing else 'none')
print('IDS:', len(ids), 'REFS:', len(refs))
