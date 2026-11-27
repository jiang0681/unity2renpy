(() => {
  const binding = Symbol.for('ying.bookNavigation');
  if (window[binding]) return;
  window[binding] = true;
  let observer;
  let activeHeading;
  const trigger = () => document.querySelector('#book-directory-button a');
  const centerLink = (container, link) => {
    if (!container || !link || !container.clientHeight) return;
    const bounds = container.getBoundingClientRect();
    const target = link.getBoundingClientRect();
    container.scrollTop += target.top - bounds.top - (container.clientHeight - target.height) / 2;
  };
  const followHeading = () => {
    const container = document.getElementById('toc-content');
    const link = container?.querySelector('a.active');
    if (!link || link === activeHeading) return;
    container.querySelector('[aria-current="location"]')?.removeAttribute('aria-current');
    link.setAttribute('aria-current', 'location');
    activeHeading = link;
    centerLink(container, link);
  };
  const centerDirectories = () => {
    centerLink(document.querySelector('.book-directory-scroll'), document.querySelector('.book-directory-scroll [aria-current="page"]'));
    centerLink(document.getElementById('toc-content'), activeHeading);
  };
  const closePanels = () => {
    document.querySelector('.book-aside')?.classList.remove('open');
    trigger()?.setAttribute('aria-expanded', 'false');
  };
  const initialize = () => {
    const post = document.getElementById('post');
    if (post && !post.querySelector(':scope > .article-content-card')) {
      const card = document.createElement('div');
      card.className = 'article-content-card';
      [...post.childNodes].forEach(node => {
        if (node.id !== 'pagination') card.append(node);
      });
      post.prepend(card);
    }
    if (post) {
      post.classList.add('article-column', 'article-container');
      post.querySelector(':scope > #pagination')?.classList.remove('needEndHide', 'hide');
    }
    if (post && !post.querySelector('[data-history-back]')) {
      const toolbar = document.createElement('div');
      toolbar.className = 'article-back';
      const back = document.createElement('a');
      back.className = 'solitude-tag st-btn tag-button';
      back.href = '#';
      back.textContent = '返回';
      back.setAttribute('role', 'button');
      back.setAttribute('title', '返回上一访问页面');
      back.setAttribute('data-history-back', '');
      back.setAttribute('data-no-pjax', '');
      toolbar.append(back);
      post.prepend(toolbar);
    }
    observer?.disconnect();
    activeHeading = undefined;
    const aside = document.querySelector('.book-aside');
    const button = trigger();
    if (!aside || !button) return;
    button.setAttribute('data-no-pjax', '');
    button.setAttribute('role', 'button');
    button.setAttribute('aria-label', '阅读目录');
    button.setAttribute('aria-controls', 'aside-content');
    button.setAttribute('aria-expanded', 'false');
    const container = document.getElementById('toc-content');
    observer = new MutationObserver(followHeading);
    observer.observe(container, { attributes: true, attributeFilter: ['class'], subtree: true });
    if (!container.querySelector('a.active')) container.querySelector('a')?.classList.add('active');
    followHeading();
    centerDirectories();
  };
  document.addEventListener('click', event => {
    if (event.target.closest('[data-history-back]')) {
      event.preventDefault();
      event.stopPropagation();
      window.history.back();
      return;
    }
    const button = event.target.closest('#book-directory-button a');
    const aside = document.querySelector('.book-aside');
    if (button && aside) {
      event.preventDefault();
      event.stopPropagation();
      if (matchMedia('(max-width: 1200px)').matches) {
        const opening = aside.classList.toggle('open');
        button.setAttribute('aria-expanded', String(opening));
      }
      requestAnimationFrame(centerDirectories);
      return;
    }
    if (!event.target.closest('.book-aside') || event.target.closest('.book-aside a')) closePanels();
  }, true);
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') closePanels();
    if (event.key === ' ' && event.target.closest('[data-history-back]')) {
      event.preventDefault();
      event.target.closest('[data-history-back]').click();
    }
    if (event.key === ' ' && event.target.closest('#book-directory-button a[role="button"]')) {
      event.preventDefault();
      event.target.closest('#book-directory-button a').click();
    }
  });
  document.addEventListener('solitude:afterNavigate', initialize);
  document.addEventListener('solitude:beforeNavigate', closePanels);
  window.addEventListener('resize', () => requestAnimationFrame(centerDirectories));
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initialize, { once: true });
  else initialize();
  window.addEventListener('load', initialize, { once: true });
})();
