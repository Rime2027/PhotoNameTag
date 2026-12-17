import re, subprocess, tempfile, os
html = open(r'C:\Users\xy\Desktop\宿舍打卡\姓名标注工具.html', encoding='utf-8').read()
blocks = re.findall(r'<script>(.*?)</script>', html, re.S)
node = os.environ.get('MIMO_NODE', 'node')
ok = True
for i, js in enumerate(blocks):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(js)
        p = f.name
    r = subprocess.run([node, '--check', p], capture_output=True, text=True)
    os.unlink(p)
    print('script block', i, ':', 'OK' if r.returncode == 0 else r.stderr[:400])
    ok = ok and r.returncode == 0
print('ALL SYNTAX:', 'OK' if ok else 'FAIL')
print('leftover refs:',
      'exportImage' in html, 'exportFilename(' in html, 'exp-fmt' in html,
      'exp-card' in html, '圆角名牌' in html, '黄字黑边' in html)
