"""Rebuild the standalone entry page after editing source files. Python 3, no dependencies."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent
html=(root/'index.html').read_text()
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'style.css').read_text()+'</style>')
for name in ['config.js','pdf.js','app.js']:
 code=(root/name).read_text()
 if name=='config.js':code='/* HOME_CONFIG_START */\n'+code+'\n/* HOME_CONFIG_END */'
 html=html.replace('<script src="'+name+'"></script>','<script>'+code+'</script>')
if len(html.encode('utf-8')) >= 500000:
    raise ValueError('HTML exceeds 500 KB. Use image paths, not embedded image data.')
(root/'Buying_a_Home.html').write_text(html)
print('Built Buying_a_Home.html')
