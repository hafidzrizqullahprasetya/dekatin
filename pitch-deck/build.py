from pathlib import Path
import base64, re
root = Path(__file__).resolve().parent
html = (root / 'deck.template.html').read_text()
for name in set(re.findall(r'\{\{([a-z]+)\}\}', html)):
    data = base64.b64encode((root / 'assets' / (name + '.png')).read_bytes()).decode()
    html = html.replace('{{' + name + '}}', 'data:image/png;base64,' + data)
assert '{{' not in html
(root / 'index.html').write_text(html)
print(f'HTML mandiri: {len(html.encode()):,} bytes')
