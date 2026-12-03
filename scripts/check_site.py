#!/usr/bin/env python3
"""Lightweight link/inventory test for the generated GitHub Pages website."""
import html as html_module, json, pathlib, sys, re
from urllib.parse import urlsplit,unquote
from bs4 import BeautifulSoup
from build import article_h1_removed, protect_math
ROOT=pathlib.Path(__file__).resolve().parents[1]
DIST=ROOT/'dist'
info=json.loads((DIST/'build-info.json').read_text())
base=info['base']
errors=[]
htmls=list(DIST.rglob('*.html'))
if len(htmls)!=361:errors.append(f'Expected 361 HTML pages, got {len(htmls)}')
for label,expected in [('concepts',309),('years',35),('papers',601),('search_records',945)]:
 if info[label]!=expected:errors.append(f'{label}: {info[label]} != {expected}')
ids_cache={}
links=0
anchored=0
for file in htmls:
 html=BeautifulSoup(file.read_text(encoding='utf-8'),'html.parser')
 if not html.select_one('h1') and file.name!='404.html':errors.append(f'Missing H1: {file.relative_to(DIST)}')
 for link in html.find_all(['a','link','script']):
  href=link.get('href') if link.name!='script' else link.get('src')
  if not href or href.startswith(('http:','https:','mailto:','tel:','data:','javascript:','//')):continue
  parsed=urlsplit(href)
  if href.startswith('#'):
   target=file
  elif href.startswith(base):
   path=unquote(parsed.path[len(base):])
   target=DIST/path
  else:
   errors.append(f'Bad prefix {file.relative_to(DIST)} -> {href[:120]}');continue
  if target.is_dir():target=target/'index.html'
  links+=1
  if not target.is_file():
   errors.append(f'Missing link {file.relative_to(DIST)} -> {href[:120]}');continue
  if parsed.fragment and target.suffix=='.html':
   anchored+=1
   if target not in ids_cache:
    ids_cache[target]={el.get('id') for el in BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser').find_all(id=True)}
   frag=unquote(parsed.fragment)
   if frag not in ids_cache[target]:
    errors.append(f'Missing anchor {file.relative_to(DIST)} -> {href[:120]}')
 if file.relative_to(DIST).parts[0] in ('concepts','years') and file.name=='index.html' and len(file.relative_to(DIST).parts)==3:
  art=html.select_one('article#article-body')
  if not art or len(art.get_text(' ',strip=True))<300:
   errors.append(f'Article suspiciously short {file.relative_to(DIST)}')
# Math rendering regression: avoid shipping raw TeX on article pages again.
# Browser-level smoke tests additionally covered 2026, 1992, and two concept articles.
math_engine=DIST/'assets/vendor/mathjax/tex-svg-full.js'
if not math_engine.is_file() or math_engine.stat().st_size < 100000:
 errors.append('MathJax SVG engine missing from the static build')
article_paths=list((DIST/'years').glob('*/index.html'))+list((DIST/'concepts').glob('*/index.html'))
for article_path in article_paths:
 markup=article_path.read_text(encoding='utf-8')
 if 'assets/vendor/mathjax/tex-svg-full.js' not in markup:
  errors.append(f'Math engine missing on {article_path.relative_to(DIST)}')
 if 'article-body' not in markup:
  errors.append(f'Article container missing on {article_path.relative_to(DIST)}')
# Check every source equation against the generated article. Currency signs in
# prose must not become math delimiters, and no source math may disappear.
math_count=0
for folder,route in [('chapters','years'),('concepts','concepts')]:
 for source in (ROOT/'content'/folder).glob('*.md'):
  target=DIST/route/source.stem/'index.html'
  if not target.is_file():continue  # The concepts index is not an article.
  body=article_h1_removed(source.read_text(encoding='utf-8'))
  if '\t' in body:
   errors.append(f'Tab/control character in math source {source.relative_to(ROOT)}')
  masked,saved=protect_math(body)
  math_count+=len(saved)
  # After removing math and literal prices, an unescaped dollar or TeX opener
  # signals a broken delimiter (including accidental currency/math pairing).
  masked=re.sub(r'(?<!\\)\$-?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?','',masked)
  if re.search(r'(?<!\\)\$|\\[([]',masked):
   errors.append(f'Unpaired math delimiter in {source.relative_to(ROOT)}')
  article=BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser').select_one('article#article-body')
  expected=(sum(not display for _,_,display in saved),sum(display for _,_,display in saved))
  actual=(len(article.select('.math-inline')),len(article.select('.equation')))
  if expected!=actual:
   errors.append(f'Math count mismatch {source.relative_to(ROOT)}: {expected} -> {actual}')
  for _,markup,display in saved:
   tex=html_module.unescape(markup)
   tex=tex.split(r'\[',1)[-1].rsplit(r'\]',1)[0] if display else tex.split(r'\(',1)[-1].rsplit(r'\)',1)[0]
   depth=0
   for index,char in enumerate(tex):
    if char in '{}' and (index==0 or tex[index-1]!='\\'):
     depth+=1 if char=='{' else -1
     if depth<0:break
   if depth or len(re.findall(r'\\left\b',tex))!=len(re.findall(r'\\right\b',tex)):
    errors.append(f'Unbalanced TeX in {source.relative_to(ROOT)}: {tex[:90]}')
# Specific regression examples raised by the user.
chapter2026=(DIST/'years/2026/index.html').read_text(encoding='utf-8')
for expected in ['class="equation"', r'\boxed{E_t(c_{t+1})=c_t}',
                 'class="math-inline"', r'\(C=C_0+c(Y-T)\)']:
 if expected not in chapter2026:
  errors.append(f'2026 chapter missing expected math fixture: {expected}')
chapter2021=BeautifulSoup((DIST/'years/2021/index.html').read_text(encoding='utf-8'),'html.parser')
if "['$', '$']" in str(chapter2021) or "['$$', '$$']" in str(chapter2021):
 errors.append('MathJax must not scan plain currency as dollar-delimited TeX')
before_after=chapter2021.find(id='7a2-a-before-after-change-is-not-a-treatment-effect').find_next_sibling('p')
if not before_after or before_after.select_one('.math-inline') or any(price not in before_after.get_text() for price in ['$24,000','$30,000','$6,000','$4,000','$2,000']):
 errors.append('2021 section 7A.2 lost or misread currency amounts')
if errors:
 print('Site checks found',len(errors),'errors; first 70:')
 print('\n'.join(errors[:70]))
 sys.exit(1)
print(f'PASS: {len(htmls)} HTML pages; {math_count} equations; {links} local links, {anchored} anchors; inventory {info}')
