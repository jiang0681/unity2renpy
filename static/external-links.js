(() => {
  const canonicalHost = new URL(document.querySelector('link[rel="canonical"]').href).host;
  const openExternally = link => {
    const url = new URL(link.getAttribute('href'), document.baseURI);
    if (!['http:', 'https:'].includes(url.protocol)) return;
    if (url.host === location.host || url.host === canonicalHost) return;
    link.target = '_blank';
    link.relList.add('noopener', 'noreferrer');
  };
  const initialize = () => document.querySelectorAll('a[href]').forEach(openExternally);
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href]');
    if (link) openExternally(link);
  }, true);
  document.addEventListener('solitude:afterNavigate', initialize);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', initialize, { once: true });
  else initialize();
})();
