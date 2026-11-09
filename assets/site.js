/* A tiny, dependency-free layer for the static research library. */
(() => {
  'use strict';
  const root = document.body;
  const base = root.dataset.base || '/';
  const $ = (selector, parent = document) => parent.querySelector(selector);
  const $$ = (selector, parent = document) => [...parent.querySelectorAll(selector)];
  const normal = value => (value || '').toString().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const html = value => (value || '').toString().replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#039;'}[char]));

  const mobileToggle = $('.mobile-nav-toggle');
  const mobileNav = $('#mobile-nav');
  if (mobileToggle && mobileNav) {
    mobileToggle.addEventListener('click', () => {
      const open = mobileToggle.getAttribute('aria-expanded') !== 'true';
      mobileToggle.setAttribute('aria-expanded', String(open));
      mobileNav.hidden = !open;
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 980) {
        mobileNav.hidden = true;
        mobileToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  const dialog = $('#search-dialog');
  const globalSearch = $('#global-search');
  const globalResults = $('#global-search-results');
  const pageSearch = $('#page-search');
  const pageResults = $('#page-search-results');
  let indexPromise = null;
  let activeResults = [];
  let activeIndex = 0;
  let activeInput = null;

  function loadIndex() {
    if (!indexPromise) {
      indexPromise = fetch(base + 'assets/search-index.json')
        .then(response => { if (!response.ok) throw new Error('Search index unavailable'); return response.json(); })
        .catch(error => { indexPromise = null; throw error; });
    }
    return indexPromise;
  }

  function findResults(index, term) {
    const q = normal(term).trim();
    if (!q) return [];
    const terms = q.split(/\s+/).filter(Boolean);
    const scored = [];
    for (const record of index) {
      const title = normal(record.title);
      const summary = normal(record.summary);
      const category = normal(record.category);
      const body = normal(record.text);
      let score = 0;
      if (title === q) score += 260;
      if (title.includes(q)) score += 125;
      if (summary.includes(q)) score += 35;
      if (category.includes(q)) score += 20;
      if (body.includes(q)) score += 16;
      let matches = true;
      for (const part of terms) {
        if (title.includes(part)) score += 26;
        else if (summary.includes(part)) score += 11;
        else if (category.includes(part)) score += 6;
        else if (body.includes(part)) score += 3;
        else { matches = false; break; }
      }
      if (matches && score > 0) {
        if (record.type === 'Concept') score += 6;
        if (record.type === 'Nobel year') score += 5;
        scored.push({record, score});
      }
    }
    scored.sort((a,b) => b.score - a.score || a.record.title.localeCompare(b.record.title));
    return scored.slice(0,30).map(item => item.record);
  }

  function fillResults(target, results, isModal, term) {
    if (!target) return;
    activeResults = isModal ? results : activeResults;
    activeIndex = 0;
    if (!term.trim()) {
      target.innerHTML = '<div class="search-empty">Try “causal inference”, “bank runs”, or “2024”.</div>';
      return;
    }
    if (!results.length) {
      target.innerHTML = '<div class="search-empty">No matches for <strong>' + html(term) + '</strong>. Try a broader term.</div>';
      return;
    }
    target.innerHTML = results.map((r,i) =>
      '<a class="search-result ' + (isModal && i === 0 ? 'selected' : '') + '" href="' + html(r.url) + '">' +
      '<span class="search-result-detail"><small>' + html(r.type.toUpperCase()) + (r.category ? ' · ' + html(r.category) : '') + '</small><strong>' + html(r.title) + '</strong><p>' + html(r.summary || '') + '</p></span>' +
      '<svg class="icon" aria-hidden="true" viewBox="0 0 24 24"><use href="#i-arrow"></use></svg></a>'
    ).join('');
    if (isModal) setSelected(0);
  }

  function setSelected(next) {
    if (!globalResults) return;
    const rows = $$('.search-result', globalResults);
    if (!rows.length) return;
    activeIndex = Math.min(Math.max(next,0),rows.length-1);
    rows.forEach((row,i) => row.classList.toggle('selected',i === activeIndex));
    rows[activeIndex].scrollIntoView({block:'nearest'});
  }

  let searchSerial = 0;
  async function search(input,output,isModal) {
    if (!input || !output) return;
    const serial = ++searchSerial;
    const query = input.value.trim();
    if (!query) {fillResults(output,[],isModal,'');return;}
    output.innerHTML = '<div class="search-empty">Searching the library…</div>';
    try {
      const index = await loadIndex();
      if (serial !== searchSerial) return;
      fillResults(output,findResults(index,query),isModal,query);
    } catch (error) {
      output.innerHTML = '<div class="search-empty">Search could not load. If viewing files locally, run a local web server or publish on GitHub Pages.</div>';
    }
  }
  let debounced = null;
  function queueSearch(input,output,modal) {
    clearTimeout(debounced);
    debounced = setTimeout(() => search(input,output,modal),120);
  }

  function openSearch() {
    if (!dialog || !globalSearch) return;
    if (!dialog.open) dialog.showModal();
    activeInput = globalSearch;
    globalSearch.focus();
    loadIndex().catch(() => {});
  }
  function closeSearch() { if (dialog && dialog.open) dialog.close(); }
  $$('[data-open-search]').forEach(button => button.addEventListener('click',openSearch));
  $$('[data-close-search]').forEach(button => button.addEventListener('click',closeSearch));
  if (dialog) {
    dialog.addEventListener('click',event => { if (event.target === dialog) closeSearch(); });
    dialog.addEventListener('close',() => { if (activeInput === globalSearch) activeInput = null; });
  }
  if (globalSearch) {
    globalSearch.addEventListener('input',() => queueSearch(globalSearch,globalResults,true));
    globalSearch.addEventListener('keydown',event => {
      if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
        event.preventDefault();setSelected(activeIndex + (event.key === 'ArrowDown' ? 1 : -1));
      }
      if (event.key === 'Enter' && activeResults[activeIndex]) {
        event.preventDefault();window.location.href = activeResults[activeIndex].url;
      }
    });
  }
  if (pageSearch) {
    const url = new URL(window.location.href);
    pageSearch.value = url.searchParams.get('q') || '';
    pageSearch.addEventListener('input',() => {
      queueSearch(pageSearch,pageResults,false);
      const current = new URL(window.location.href);
      if (pageSearch.value.trim()) current.searchParams.set('q',pageSearch.value.trim());
      else current.searchParams.delete('q');
      history.replaceState({},'',current);
    });
    if (pageSearch.value.trim()) search(pageSearch,pageResults,false);
  }
  document.addEventListener('keydown',event => {
    const focus = document.activeElement;
    const typing = focus && (focus.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(focus.tagName));
    if ((event.key === '/' && !typing) || ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k')) {
      event.preventDefault();openSearch();
    }
  });

  // Entirely local filtering for year and concept browse pages.
  const yearFilter = $('#year-filter');
  if (yearFilter) {
    const rows = $$('[data-year-item]');
    const empty = $('#year-empty');
    yearFilter.addEventListener('input',() => {
      const q = normal(yearFilter.value.trim());let found = 0;
      rows.forEach(row => {const show = normal(row.dataset.filter).includes(q);row.hidden = !show;if(show) found++;});
      if (empty) empty.hidden = !!found;
    });
  }
  const conceptFilter = $('#concept-filter');
  const conceptTopic = $('#concept-topic-filter');
  if (conceptFilter && conceptTopic) {
    const items = $$('[data-concept-item]');
    const groups = $$('.letter-section');
    const count = $('#concept-visible-count');
    const empty = $('#concept-empty');
    const alphabet = $$('.alphabet-nav a');
    function apply() {
      const q = normal(conceptFilter.value.trim());const topic = conceptTopic.value;
      let found = 0;
      items.forEach(item => {
        const match = normal(item.dataset.filter).includes(q) && (!topic || item.dataset.topics.split(' ').includes(topic));
        item.hidden = !match;if(match)found++;
      });
      groups.forEach(group => {group.hidden = !group.querySelector('[data-concept-item]:not([hidden])');});
      alphabet.forEach(link => {link.hidden = !!((document.getElementById(link.hash.slice(1)) || {}).hidden);});
      if(count) count.textContent=String(found);
      if(empty) empty.hidden=!!found;
    }
    conceptFilter.addEventListener('input',apply);
    conceptTopic.addEventListener('change',apply);
    const chosen = new URLSearchParams(location.search).get('topic');
    if (chosen && [...conceptTopic.options].some(option=>option.value===chosen)){conceptTopic.value=chosen;apply();}
  }
  const paperFilter = $('#paper-filter');
  const paperYear = $('#paper-year-filter');
  if (paperFilter && paperYear) {
    const rows = $$('[data-paper-item]');
    const count = $('#paper-visible-count');
    const empty = $('#paper-empty');
    function applyPapers() {
      const q=normal(paperFilter.value.trim());const year=paperYear.value;let found=0;
      rows.forEach(row=>{const show=normal(row.dataset.filter).includes(q)&&(!year||row.dataset.year===year);row.hidden=!show;if(show)found++;});
      if(count)count.textContent=String(found);
      if(empty)empty.hidden=!!found;
    }
    paperFilter.addEventListener('input',applyPapers);
    paperYear.addEventListener('change',applyPapers);
  }

  const article = $('#article-body');
  if (article) {
    // Mathematical typesetting is handled by locally bundled MathJax (loaded by layout.html).
    // The original Markdown/TeX remains in the source content for future revisions.
    const toc = $('#article-toc');
    const heads = [...article.querySelectorAll('h2[id],h3[id]')];
    const items = toc ? $$('a[href^="#"]',toc) : [];
    if (heads.length && items.length && 'IntersectionObserver' in window) {
      const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            const id='#'+entry.target.id;
            items.forEach(link=>link.classList.toggle('active',link.getAttribute('href')===id));
          }
        }
      },{rootMargin:'-120px 0px -72% 0px',threshold:0});
      heads.forEach(h=>observer.observe(h));
    }
    const progress = $('#reading-progress');
    if (progress) {
      let ticking=false;
      function update() {
        const rect=article.getBoundingClientRect();
        const total=Math.max(1,article.offsetHeight - window.innerHeight + 140);
        const scrolled=Math.min(total,Math.max(0,120-rect.top));
        progress.style.width=(100*scrolled/total).toFixed(2)+'%';
        ticking=false;
      }
      window.addEventListener('scroll',()=>{if(!ticking){requestAnimationFrame(update);ticking=true;}},{passive:true});
      window.addEventListener('resize',update);
      update();
    }
    $$('[data-copy-url]').forEach(btn=>btn.addEventListener('click',async()=>{
      try {
        await navigator.clipboard.writeText(location.href);
        const label = btn.querySelector('span');
        if(label){label.textContent='Copied!';setTimeout(()=>label.textContent='Copy link',1800);}
      } catch(error) {
        const label=btn.querySelector('span');if(label)label.textContent='Copy unavailable';
      }
    }));
  }
})();
