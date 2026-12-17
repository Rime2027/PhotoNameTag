"""校验 index.html 内联脚本的语法与元素引用（开发辅助）。

用法：python scripts/check_syntax.py
"""
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HTML_PATH = os.path.join(ROOT, 'index.html')

html = open(HTML_PATH, encoding='utf-8').read()
blocks = re.findall(r'<script>(.*?)</script>', html, re.S)
ok = True
for i, js in enumerate(blocks):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(js)
        p = f.name
    node = os.environ.get('MIMO_NODE', 'node')
    r = subprocess.run([node, '--check', p], capture_output=True, text=True)
    os.unlink(p)
    status = 'OK' if r.returncode == 0 else r.stderr[:400]
    print('script block %d: %s' % (i, status))
    ok = ok and r.returncode == 0

print('ALL SYNTAX:', 'OK' if ok else 'FAIL')
sys.exit(0 if ok else 1)
