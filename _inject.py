import re, subprocess, tempfile, os, sys

html_path = r'C:\Users\xy\Desktop\宿舍打卡\姓名标注工具.html'
vue_path = os.path.join(os.environ['TEMP'], 'vuedl', 'node_modules', 'vue', 'dist', 'vue.global.prod.js')

html = open(html_path, encoding='utf-8').read()
vue = open(vue_path, encoding='utf-8').read()

assert '/*__VUE_RUNTIME__*/' in html, 'placeholder missing'
assert '</script' not in vue.lower(), 'vue runtime contains </script>, needs escaping'
assert '/*__JS_STORE__*/' not in html and '/*__JS_COMPONENTS__*/' not in html, 'JS markers left over'

out = html.replace('/*__VUE_RUNTIME__*/', vue)
open(html_path, 'w', encoding='utf-8').write(out)
print('injected, size =', len(out))

# 校验所有 script 块语法
blocks = re.findall(r'<script>(.*?)</script>', out, re.S)
node = os.environ.get('MIMO_NODE', 'node')
ok = True
for i, js in enumerate(blocks):
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write(js)
        p = f.name
    r = subprocess.run([node, '--check', p], capture_output=True, text=True)
    os.unlink(p)
    status = 'OK' if r.returncode == 0 else r.stderr[:400]
    print('script block', i, ':', status)
    ok = ok and r.returncode == 0
print('ALL SYNTAX:', 'OK' if ok else 'FAIL')
print('vue marker replaced:', '/*__VUE_RUNTIME__*/' not in out)
