#!/usr/bin/env python3
# Uebertraegt die sichtbare FAQ aus index.html wortgleich ins JSON-LD und in llms.txt.
# Nach jeder Aenderung an der FAQ ausfuehren:  python3 tools/faq-abgleich.py
import html, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
p = os.path.join(R, 'index.html'); s = open(p, encoding='utf-8').read()
teil = s[s.index('<div class="faq">'):]
teil = teil[:teil.index('</section>')]
faq = [(html.unescape(q), html.unescape(re.sub(r'<[^>]+>', '', a)))
       for q, a in re.findall(r'<summary>(.*?)</summary><div><p>(.*?)</p>', teil, re.S)]
m = re.search(r'(<script type="application/ld\+json">\n)(.*?)(\n</script>)', s, re.S)
d = json.loads(m.group(2))
next(x for x in d['@graph'] if x['@type'] == 'FAQPage')['mainEntity'] = [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]
open(p, 'w', encoding='utf-8').write(s[:m.start(2)] + json.dumps(d, ensure_ascii=False, indent=1) + s[m.end(2):])
p = os.path.join(R, 'llms.txt'); t = open(p, encoding='utf-8').read()
a, b = t.index('## Häufige Fragen'), t.index('## Kontakt')
open(p, 'w', encoding='utf-8').write(t[:a] + '## Häufige Fragen\n\n' + '\n'.join(f'### {q}\n{x}\n' for q, x in faq) + '\n' + t[b:])
print(len(faq), 'Fragen abgeglichen')
