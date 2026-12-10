(() => {
  const dialog = document.querySelector('#site-search');
  const trigger = document.querySelector('[data-search-open]');
  if (!dialog || !trigger || !dialog.showModal) return;
  const input = dialog.querySelector('input');
  const status = dialog.querySelector('#search-status');
  const results = dialog.querySelector('#search-results');
  const normalize = text => text.normalize('NFKC').toLocaleLowerCase().replace(/\s+/g, ' ').trim();
  let index;
  let loading;
  let revision = 0;
  let timer;

  const loadIndex = () => {
    if (!loading) {
      loading = fetch(dialog.dataset.index).then(response => {
        if (!response.ok) throw new Error('Search index unavailable');
        return response.json();
      }).then(pages => {
        index = pages.map(page => ({ ...page, titleText: normalize(page.title),
          descriptionText: normalize(page.description), bodyText: normalize(page.content) }));
        return index;
      }).catch(error => { loading = undefined; throw error; });
    }
    return loading;
  };

  async function search() {
    const current = ++revision;
    const query = normalize(input.value);
    results.replaceChildren();
    if (!query) {
      status.textContent = '搜索课程标题、大纲和资料正文，可用空格组合多个关键词。';
      return;
    }
    status.textContent = '正在搜索…';
    try {
      const pages = index || await loadIndex();
      if (current !== revision) return;
      const terms = [...new Set(query.split(' '))];
      const matches = pages.map(page => {
        let score = 0;
        for (const term of terms) {
          const value = (page.titleText.includes(term) ? 12 : 0)
            + (page.descriptionText.includes(term) ? 5 : 0)
            + (page.bodyText.includes(term) ? 1 : 0);
          if (!value) return null;
          score += value;
        }
        return { page, score };
      }).filter(Boolean).sort((a, b) => b.score - a.score || a.page.title.localeCompare(b.page.title, 'zh-CN'));
      status.textContent = matches.length ? `找到 ${matches.length} 个页面` : '没有找到相关页面，试试更短的关键词或其他说法。';
      for (const { page } of matches) {
        const item = document.createElement('li');
        const link = document.createElement('a');
        const title = document.createElement('h3');
        const type = document.createElement('span');
        const summary = document.createElement('p');
        link.href = page.url;
        title.textContent = page.title;
        type.className = 'search-result-type';
        type.textContent = page.section === 'courses' ? '课程' : '资料';
        // Show the matching body passage when the description doesn't contain the query.
        const content = page.content.replace(/\s+/g, ' ').trim();
        const position = normalize(content).indexOf(terms[0]);
        const start = Math.max(0, position - 36);
        summary.textContent = terms.some(term => page.descriptionText.includes(term))
          ? page.description : `${start ? '…' : ''}${content.slice(start, start + 150)}${content.length > start + 150 ? '…' : ''}`;
        link.append(type, title, summary);
        item.append(link);
        results.append(item);
      }
    } catch {
      if (current === revision) status.textContent = '搜索暂时不可用，请检查网络后重新输入，或从课程和资料目录浏览。';
    }
  }

  trigger.hidden = false;
  trigger.addEventListener('click', () => { dialog.showModal(); input.focus(); search(); });
  dialog.querySelector('.search-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    const rect = dialog.getBoundingClientRect();
    if (event.target === dialog && (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom)) dialog.close();
  });
  dialog.addEventListener('keydown', event => {
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopPropagation();
      dialog.close();
    }
  });
  dialog.addEventListener('close', () => { ++revision; trigger.focus(); });
  input.addEventListener('input', event => {
    ++revision;
    clearTimeout(timer);
    if (!event.isComposing) timer = setTimeout(search, 120);
  });
  input.addEventListener('compositionend', () => { clearTimeout(timer); timer = setTimeout(search, 120); });
  document.addEventListener('keydown', event => {
    if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
      event.preventDefault();
      if (dialog.open) dialog.close(); else { dialog.showModal(); input.focus(); search(); }
    }
  });
})();
