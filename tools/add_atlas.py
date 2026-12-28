"""Put a new Atlas page into the website, with the site's menu and footer.

Run from the website folder:  python3 tools/add_atlas.py path/to/new/atlas/index.html
It writes atlas/index.html. Nothing else changes.
"""
import re, sys

page = open(sys.argv[1], encoding='utf-8').read()

def swap(old, new):
    global page
    if page.count(old) != 1:
        sys.exit('The Atlas page has changed shape: could not find ' + old[:60])
    page = page.replace(old, new)

if '{% raw %}' in page or '{% endraw %}' in page:
    sys.exit('This file already has the website menu in it. Use the plain Atlas file.')
swap('<html lang="en">', '<html lang="en" data-theme="light">')
swap('<style>\n:root', '{% endraw %}{% include testsite.html %}<link rel="stylesheet" href="{{ \'/assets/menu.css\' | relative_url }}">\n<link rel="icon" href="{{ \'/images/icon.png\' | relative_url }}">{% raw %}\n<style>\n:root')
swap('</head><body>', '</head><body>{% endraw %}{% include menu.html %}{% raw %}')
page = re.sub(r'<div class="top"><p class="org">.*?</p><a href="https://www.bdc.org.in/">.*?</a></div>', '', page)
swap('</body>', '{% endraw %}{% include foot.html %}{% raw %}</body>')
open('atlas/index.html', 'w', encoding='utf-8').write('---\nlayout: null\ntitle: Bengal Development Atlas\nsection: atlas\n---\n{% raw %}' + page + '{% endraw %}\n')
print('Done: atlas/index.html')
