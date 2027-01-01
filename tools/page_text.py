"""The words of a guide page as plain text, with its pictures (alt) and data-... names: to read a page fast.
    python3 tools/page_text.py guides/bandaged-3x3-tiles/index.html"""
import re,html,sys
t=open(sys.argv[1]).read()
t=re.sub(r'<style.*?</style>|<script.*?</script>','',t,flags=re.S)
t=re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>',r' [IMG \1] ',t)
t=re.sub(r'<(\w+)[^>]*?((?: (?:data-[\w-]+|id)="[^"]*")+)[^>]*>',r'\n{\1\2} ',t)
t=re.sub(r'</?(p|div|h\d|li|tr|section|table|ol|ul|figure|details|summary)[^>]*>','\n',t)
t=html.unescape(re.sub(r'<[^>]+>',' ',t))
print(re.sub(r'\n\s*\n+','\n',re.sub(r'[ \t]+',' ',t)))
