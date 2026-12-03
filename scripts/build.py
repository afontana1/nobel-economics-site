#!/usr/bin/env python3
"""Build the Nobel Economics static site from original Markdown.

Usage: python scripts/build.py --base /nobel-economics/
The base option supports GitHub Pages repository subpaths.
"""
from __future__ import annotations
import argparse, csv, hashlib, html, json, os, pathlib, posixpath, re, shutil, sys, unicodedata
from collections import defaultdict
from urllib.parse import urlsplit, unquote
import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markdown_it import MarkdownIt

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'content'
TEMPLATES = ROOT / 'templates'
DIST = ROOT / 'dist'

TOPICS = [
  dict(id='macro', name='Macroeconomics & Policy', short='Macroeconomics', icon='activity', description='Inflation, expectations, business cycles, and monetary policy.'),
  dict(id='micro', name='Markets & Competition', short='Markets', icon='scale', description='Prices, incentives, firm behavior, and market design.'),
  dict(id='game', name='Game Theory & Mechanisms', short='Game theory', icon='network', description='Strategic interaction, auctions, contracts, and matching.'),
  dict(id='metrics', name='Econometrics & Causality', short='Econometrics', icon='chart', description='Identification, experiments, statistical models, and evidence.'),
  dict(id='finance', name='Finance & Banking', short='Finance', icon='landmark', description='Asset pricing, financial institutions, and systemic risk.'),
  dict(id='growth', name='Growth & Institutions', short='Growth', icon='sprout', description='Innovation, historical development, and institutional change.'),
  dict(id='trade', name='Trade & Geography', short='Trade', icon='globe', description='International trade, geography, and cross-border economics.'),
  dict(id='behavior', name='People & Behavior', short='People', icon='users', description='Labor, poverty, inequality, behavioral economics, and welfare.'),
  dict(id='public', name='Climate & Public Economics', short='Public economics', icon='leaf', description='Public goods, taxation, environment, and public policy.'),
]
PATTERNS = {
  'macro': r'aggregate|business-cycle|monetary|taylor-|phillips|new-keynesian|inflation|forward-guidance|lucas-|consumption|permanent-income|liquidity-constraints|time-consistency|policy-regime|policy-commitment|policy-invariance|rational-expectations|surprise-supply|real-business-cycle|fiscal|disinflation|expectations-augmented|euler-equation|calibrated-dsge|time-to-build|forecast-error-variance|structural-var|structural-shock|impulse-response|proxy-svar|uncovered-interest-parity|exchange-rate-regimes|mundell-fleming|impossible-trinity|optimum-currency|foreign-exchange-intervention|foreign-currency-balance',
  'micro': r'market-power|consumer-welfare|deadweight-loss|natural-monopoly|monopolistic-competition|competition-and|vertical-|hold-up|incomplete-contract|contract-theory|principal-agent|incentive-regulation|price-index|ces-preferences|demand-system|unit-values|random-utility|pareto-efficiency|asset-specificity|residual-control|ownership-and-investment|asymmetric-information|adverse-selection|moral-hazard|signaling|screening|credit-rationing|competitive-insurance|risk-neutral|information|welfare-function|public-goods|lindahl-pricing|externalities',
  'game': r'game|nash|equilibr|focal-|correlated|common-knowledge|mechanism|auction|matching|kidney|deferred-acceptance|top-trading|vcg-|virtual-valuation|incentive-compatibility|revelation-principle|implementation|maskin-|monitoring-repeated|repeated-games|strategy-proof|justified-envy|budget-balance|signaling|screening|linkage-principle|public-goods-provision|core-selecting',
  'metrics': r'causal|inference|instrument|regression|identification|difference-in-differences|event-study|randomized|randomization|selection|bootstrap|cointegration|unit-root|weak-exogeneity|panel|likelihood|gmm|heteroskedastic|cluster-|local-average|natural-experiment|counterfactual|cross-fitting|doubly-robust|inverse-|overidentification|external-validity|treatment-effect|synthetic-control|granger-|partial-identification|empirical|sample-|survey-|anderson-rubin|structural-break|error-correction|arch-|garch-|heterogeneous|intention-to-treat|proxy-svar|historical-instrument',
  'finance': r'bank|financial|asset-pricing|capital-asset|asset-price|portfolio|option|volatility|hedg|value-at-risk|risk-neutral|credit|deposit|liquidity|lender-of-last-resort|no-arbitrage|contingent-claims|stochastic-discount|mean-variance|state-price|delta-|replicating|return-predictability|excess-volatility|efficient-markets|factor-pricing|structural-credit',
  'growth': r'growth|innovation|knowledge|capital|solow|creative-destruction|increasing-returns|institut|historical|cliometric|social-savings|productivity|human-capital|political-|de-jure|path-dependence|settler-|capacity|mokr|directed-technical|golden-rule|stock-of-knowledge|appropriability|propositional|economic-geography|agglomeration|research-entry|quality-step|reversal-of-fortune|core-periphery|policy-commitment',
  'trade': r'trade|iceberg|geography|gravity|agglomeration|market-access|foreign-currency|exchange-rate|marshall-lerner|multilateral-resistance|comparative-advantage|home-market|intra-industry|heterogeneous-firms|core-periphery|currency-area|regional|foreign-exchange|international',
  'behavior': r'behavior|labor|labour|employment|wage|job|search-and-matching|beveridge|greedy-jobs|child-penalty|poverty|income-mobility|inequality|welfare|household|choice-architecture|endowment-effect|mental-accounting|prospect-theory|present-bias|education|discounting|capability|random-utility|full-income|rank-rank|intergenerational|earnings-gap|human-capital|entitlement|food-security',
  'public': r'carbon|climate|social-cost|public-|tax|congestion|resource-stock|environment|policy-assignment|political-|polycentric|commons|common-pool|negative-externalities|marginal-abatement|optimal-income|fiscal|lindahl|food-security|entitlement|cost-benefit|collective',
}
MATCHERS = {name: re.compile(pattern) for name,pattern in PATTERNS.items()}


def slugify(value: str) -> str:
  value = unicodedata.normalize('NFKD', str(value))
  value = ''.join(c for c in value if not unicodedata.combining(c))
  value = re.sub(r'[^\w\s-]', '', value.lower(), flags=re.UNICODE)
  return re.sub(r'[-\s_]+','-',value).strip('-') or 'section'


def split_frontmatter(text: str):
  if text.startswith('---\n'):
    parts = text.split('\n---\n', 1)
    if len(parts) == 2:
      try:
        return yaml.safe_load(parts[0][4:]) or {}, parts[1]
      except yaml.YAMLError:
        return {},parts[1]
  return {}, text


def plain(value: str) -> str:
  value = re.sub(r'!?\[([^\]]+)\]\([^)]*\)',r'\1',value)
  value = re.sub(r'<[^>]+>', '', value)
  value = re.sub(r'[`*_#>~]','',value)
  value = re.sub(r'\$+', '', value)
  return re.sub(r'\s+', ' ', value).strip()


def extract_description(body: str, n=160) -> str:
  paras=[]
  for para in re.split(r'\n\s*\n',body):
    if para.lstrip().startswith(('#','---','$$','|','- ','* ','```','>', '\\[','\\(')):
      continue
    clean=plain(para)
    if len(clean)>65 and not re.match(r'(?i)(editorial status|revision status|reading route):',clean):
      paras.append(clean)
  if not paras:
    return 'Detailed research explanations, worked examples, and primary sources.'
  result=paras[0]
  if len(result)>n:
    cut=result[:n].rsplit(' ',1)[0]
    return cut.rstrip(' ,;:.')+'…'
  return result


def article_topics(slug: str, chapter_years=None) -> list[str]:
  topics=[topic_id for topic_id, matcher in MATCHERS.items() if matcher.search(slug)]
  if not topics:
    topics=['micro']
  return topics[:3]


def header_title(body: str, fallback: str) -> str:
  match = re.search(r'(?m)^#\s+(.+?)\s*$',body)
  return plain(match.group(1)) if match else fallback


def article_h1_removed(body: str):
  return re.sub(r'(?m)^#\s+.*?\n','',body,count=1)


def text_index(body: str) -> str:
  text = re.sub(r'```.*?```',' ', body, flags=re.S)
  text = re.sub(r'\$\$.*?\$\$',' ', text, flags=re.S)
  text = re.sub(r'\$[^\n$]+\$',' ',text)
  return plain(text)[:42000]


def protect_math(src: str):
  """Preserve TeX intact while Markdown processes prose and links."""
  stored=[]
  currency_number=re.compile(r'\$-?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?')
  def store(math: str, display: bool):
    key=f'NEQPLACEHOLDER{len(stored):06d}END'
    span=('\\['+math+'\\]') if display else ('\\('+math+'\\)')
    if display:
      htmlcode='<div class="equation" role="group" aria-label="Mathematical equation">'+html.escape(span)+'</div>'
    else:
      htmlcode='<span class="math-inline">'+html.escape(span)+'</span>'
    stored.append((key,htmlcode,display))
    return ('\n\n'+key+'\n\n') if display else key
  def inline_math(part: str):
    def escaped(pos: int):
      start=pos
      while start and part[start-1]=='\\':
        start-=1
      return (pos-start)%2==1
    def currency(pos: int):
      match=currency_number.match(part,pos)
      if not match:
        return None
      after=part[match.end():match.end()+1]
      # A closing $ means this is $2$ or $0.25$, not a price.
      if after=='$':
        return None
      # Comma-separated vectors such as $1,2,3$ are TeX, not prices.
      next_char=part[match.end()+1:match.end()+2]
      if after==',' and next_char and next_char in '0123456789-.':
        return None
      if not after or after.isspace() or after in ',.;:!?)}]*_':
        return match.end()
      # Also cover adjacent prices in arithmetic prose: $50,000-$47,000.
      if after=='-' and ',' in match.group():
        return match.end()
      return None
    out=[]
    i=0
    while i<len(part):
      if part[i]!='$' or escaped(i) or (i and part[i-1]=='$') or part[i:i+2]=='$$':
        out.append(part[i]);i+=1;continue
      end=currency(i)
      if end is not None:
        out.append(part[i:end]);i=end;continue
      j=i+1
      while j<len(part) and part[j]!='\n':
        if part[j]=='$' and not escaped(j) and part[j:j+2]!="$$" and (j+1==len(part) or part[j+1]!='$'):
          break
        j+=1
      if j<len(part) and part[j]=='$' and j>i+1 and not part[i+1].isspace() and not part[j-1].isspace():
        out.append(store(part[i+1:j],False));i=j+1
      else:
        out.append(part[i]);i+=1
    return ''.join(out)
  # Preserve fenced code literally; match equations only in non-fenced regions.
  out=[]
  for part in re.split(r'(?ms)(^```.*?^```\s*$|^~~~.*?^~~~\s*$)',src):
    if part.startswith(('```','~~~')):
      out.append(part);continue
    part=re.sub(r'(?<!\\)\$\$(.+?)\$\$',lambda m:store(m.group(1),True),part,flags=re.S)
    part=re.sub(r'(?<!\\)\\\[(.+?)\\\]',lambda m:store(m.group(1),True),part,flags=re.S)
    part=re.sub(r'(?<!\\)\\\((.+?)\\\)',lambda m:store(m.group(1),False),part,flags=re.S)
    part=inline_math(part)
    out.append(part)
  return ''.join(out),stored


def make_md_renderer(url_from_path):
  md=MarkdownIt('default',{'html':True,'linkify':False,'typographer':True}).enable('table')
  def render(body: str, filename: str):
    body=article_h1_removed(body)
    body=re.sub(r'(?mi)^\*\*(?:Editorial status|Revision status):\*\*[^\n]*\n?', '', body)
    body, saved=protect_math(body)
    tokens=md.parse(body)
    toc=[];heads=set()
    for i,t in enumerate(tokens):
      if t.type=='heading_open' and i+1<len(tokens):
        raw=tokens[i+1].content
        key=slugify(raw)
        original=key;seq=2
        while key in heads:
          key=f'{original}-{seq}';seq+=1
        heads.add(key)
        t.attrSet('id',key)
        if t.tag in ('h2','h3') and len(toc)<40:
          toc.append({'title':plain(raw),'id':key,'level':int(t.tag[1])})
      if t.type=='inline':
        for child in t.children or []:
          if child.type=='link_open':
            old=child.attrGet('href') or ''
            child.attrSet('href',url_from_path(filename,old))
            if old.startswith(('https://','http://')):
              child.attrSet('target','_blank')
              child.attrSet('rel','noopener noreferrer')
    rendered=md.renderer.render(tokens,md.options,{})
    for key,code,display in saved:
      if display:
        rendered=rendered.replace('<p>'+key+'</p>\n',code+'\n')
        rendered=rendered.replace('<p>'+key+'</p>',code)
      rendered=rendered.replace(key,code)
    return rendered,toc
  return render


def main():
  parser=argparse.ArgumentParser()
  parser.add_argument('--base',default='/',help='Base URL prefix, e.g. /nobel-economics/')
  parser.add_argument('--out',default=str(DIST))
  args=parser.parse_args()
  base='/'+args.base.strip('/')+'/' if args.base.strip('/') else '/'
  out=pathlib.Path(args.out).resolve()
  if out.exists():shutil.rmtree(out)
  out.mkdir(parents=True)
  shutil.copytree(ROOT/'assets',out/'assets')
  (out/'.nojekyll').write_text('')
  (out/'404.html').write_text('<!DOCTYPE html><meta charset="utf-8"><title>Not found</title><meta http-equiv="refresh" content="0;url='+base+'">',encoding='utf-8')

  def url(path='/'):
    return base+path.lstrip('/')

  def link_from_markdown(filename,href):
    if not href or href.startswith(('https:','http:','mailto:','tel:','data:','javascript:')):
      return href
    if href.startswith('#'):return href
    parsed=urlsplit(href)
    p=unquote(parsed.path)
    if p.startswith('/'):
      target=p.lstrip('/')
    else:
      target=posixpath.normpath(posixpath.join(posixpath.dirname(filename),p))
    if target=='index.md':new='/'
    elif target=='concepts/index.md':new='/concepts/'
    elif target=='catalog/35-year-guide.md':new='/years/'
    elif target=='catalog/bibliography.md':new='/bibliography/'
    elif re.fullmatch(r'chapters/\d{4}\.md',target):new='/years/'+target[-7:-3]+'/'
    elif re.fullmatch(r'concepts/[a-z0-9-]+\.md',target):new='/concepts/'+target[9:-3]+'/'
    elif target.endswith('.csv') or target.endswith('.json'):
      # Source data stays in content, also published for public reuse.
      new='/data/'+posixpath.basename(target)
    else:
      new='/'+target.lstrip('/')
    return url(new.lstrip('/'))+('#'+parsed.fragment if parsed.fragment else '')

  render_md=make_md_renderer(link_from_markdown)

  years=json.loads((CONTENT/'catalog/years.json').read_text(encoding='utf-8'))
  year_by_number={int(y['year']):y for y in years}
  concept_index=(CONTENT/'concepts/index.md').read_text(encoding='utf-8')
  concept_labels={f:' '.join(label.split()) for label,f in re.findall(r'\[([^\]]+)\]\(([a-z0-9-]+)\.md\)',concept_index)}
  concepts=[]
  for p in sorted((CONTENT/'concepts').glob('*.md')):
    if p.name=='index.md':continue
    raw=p.read_text(encoding='utf-8')
    front,body=split_frontmatter(raw)
    slug=p.stem
    title=concept_labels.get(slug) or front.get('title') or header_title(body,slug.replace('-',' ').title())
    content_title=header_title(body,title)
    yrefs=front.get('related_prize_years',[])
    if not isinstance(yrefs,list):yrefs=[]
    yrefs=[int(y) for y in yrefs if str(y).isdigit() and int(y) in year_by_number]
    article={
      'slug':slug,'title':title,'h1':content_title,'url':url('concepts/'+slug+'/'),
      'description':extract_description(body),'front':front,'body':body,'source':'concepts/'+p.name,
      'topic_ids':article_topics(slug),'year_refs':yrefs,
      'read_minutes':max(1,round(len(body.split())/215)),
    }
    concepts.append(article)
  concept_by_slug={c['slug']:c for c in concepts}
  for y in years:
    y['url']=url('years/'+str(y['year'])+'/')
    raw=(CONTENT/'chapters'/f"{y['year']}.md").read_text(encoding='utf-8')
    fm,body=split_frontmatter(raw)
    y['body']=body;y['front']=fm
    y['reading']=max(1,round(len(body.split())/215))
    related=[slug for slug in fm.get('topics',[]) if slug in concept_by_slug]
    related+=[c['slug'] for c in concepts if y['year'] in c['year_refs'] and c['slug'] not in related]
    y['related']=[concept_by_slug[s] for s in related[:12]]
    year_tags=' '.join((y.get('topics') or [])).lower()
    matches=[id for id,matcher in MATCHERS.items() if matcher.search(slugify(year_tags))]
    y['topic_ids']=matches[:2] or ['growth']

  # Cross-links inside articles are useful recommendations even if metadata is sparse.
  for c in concepts:
    linked=re.findall(r'\]\((?:\.\./concepts/)?([a-z0-9-]+)\.md(?:#[^)]*)?\)',c['body'])
    related_slugs=list(dict.fromkeys(s for s in linked if s!=c['slug'] and s in concept_by_slug))
    c['related']=[concept_by_slug[s] for s in related_slugs[:7]]
    c['related_years']=[year_by_number[y] for y in c['year_refs'][:6]]

  for t in TOPICS:
    t['url']=url('topics/'+t['id']+'/')
    t['concepts']=[c for c in concepts if t['id'] in c['topic_ids']]
    t['years']=[y for y in years if t['id'] in y['topic_ids']]

  env=Environment(loader=FileSystemLoader(TEMPLATES),autoescape=select_autoescape(['html']))
  env.globals.update(url=url,topics=TOPICS,base=base,site_name='Nobel Economics',count_concepts=len(concepts),count_years=len(years))
  def write(rel,template,**data):
    dst=out/rel
    if rel.endswith('/'):
      dst=dst/'index.html'
    elif dst.suffix=='' and rel!='':
      dst=dst/'index.html'
    dst.parent.mkdir(parents=True,exist_ok=True)
    page=env.get_template(template).render(**data)
    dst.write_text(page,encoding='utf-8')

  def base_data(section,title,description):
    return {'section':section,'page_title':title,'page_description':description}

  write('index.html','home.html',**base_data('home','Nobel Economics — Explore ideas that changed economics','A free research library with Nobel prize chapters, 309 economics concepts, and original sources.'),years=years,concepts=concepts)
  write('years/','years.html',**base_data('years','Nobel Years | Nobel Economics','Browse 35 Nobel economics research chapters, 1992 to 2026.'),years=years)
  write('concepts/','concepts.html',**base_data('concepts','Concept Encyclopedia | Nobel Economics','Explore 309 detailed economics concepts by topic or name.'),concepts=concepts)
  write('topics/','topics.html',**base_data('topics','Research Topics | Nobel Economics','Discover the themes connecting Nobel economics research.'),topic_list=TOPICS)

  for topic in TOPICS:
    write('topics/'+topic['id']+'/', 'topic.html',**base_data('topics',topic['name']+' | Nobel Economics',topic['description']),topic=topic)

  for c in concepts:
    content,toc=render_md(c['body'],c['source'])
    write('concepts/'+c['slug']+'/', 'article.html',**base_data('concepts',c['title']+' | Nobel Economics',c['description']),kind='concept',item=c,content=content,toc=toc)

  for y in years:
    content,toc=render_md(y['body'],'chapters/'+str(y['year'])+'.md')
    write('years/'+str(y['year'])+'/', 'article.html',**base_data('years',str(y['year'])+' Nobel Economics | '+y['prize_research_short'],y['plain_english']),kind='year',item=y,content=content,toc=toc)

  with (CONTENT/'catalog/papers.csv').open(newline='',encoding='utf-8') as f:
    papers=list(csv.DictReader(f))
  for i,p in enumerate(papers):
    p['anchor']='source-'+str(i+1)
    p['year']=str(p.get('associated_prize_year') or '')
    p['authors']=p.get('authors','').replace(';',',')
  write('bibliography/','bibliography.html',**base_data('bibliography','Bibliography | Nobel Economics','Research papers, award materials, and primary sources.'),papers=papers)
  write('search/','search.html',**base_data('search','Search | Nobel Economics','Search Nobel years, concepts, and the research bibliography.'))
  write('about/','about.html',**base_data('about','About this library | Nobel Economics','About the educational research library and its editorial scope.'))

  # Copy the structured data for readers who want to reuse the public year catalog.
  (out/'data').mkdir(exist_ok=True)
  for fn in ('years.json','years.csv','papers.csv'):
    source=CONTENT/'catalog'/fn
    if source.exists():shutil.copyfile(source,out/'data'/fn)

  search_records=[]
  for c in concepts:
    search_records.append({'title':c['title'],'type':'Concept','url':c['url'],'summary':c['description'],'category':' · '.join(t['short'] for t in TOPICS if t['id'] in c['topic_ids']),'text':text_index(c['body'])})
  for y in years:
    search_records.append({'title':str(y['year'])+' · '+y['prize_research_short'],'type':'Nobel year','url':y['url'],'summary':', '.join(y['laureates'])+' — '+y['plain_english'],'category':str(y['year']),'text':text_index(y['body'])})
  for p in papers:
    search_records.append({'title':p['title'],'type':'Source','url':url('bibliography/#'+p['anchor']),'summary':p['authors']+' · '+str(p.get('original_publication_year') or ''),'category':p['year'],'text':(p['authors']+' '+p['title']+' '+p.get('venue_or_type',''))})
  (out/'assets'/'search-index.json').write_text(json.dumps(search_records,ensure_ascii=False,separators=(',',':')),encoding='utf-8')

  # Minimal build metadata and a relative-path smoke test are available to tests.
  build_info={'years':len(years),'concepts':len(concepts),'papers':len(papers),'topics':len(TOPICS),'search_records':len(search_records),'base':base}
  (out/'build-info.json').write_text(json.dumps(build_info,indent=2),encoding='utf-8')
  print('Built',build_info,'->',out)

if __name__ == '__main__':main()
