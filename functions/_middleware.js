// Cloudflare Pages middleware for every request.
// For HTML pages: allows search engines to index the site and adds the Blog link to the header and footer.
export async function onRequest(context) {
  const res = await context.next();
  const type = res.headers.get('content-type') || '';
  if (!type.includes('text/html')) return res;
  return new HTMLRewriter()
    .on('meta[name="robots"]', { element(el) { el.setAttribute('content', 'index,follow'); } })
    .on('nav.main a[href="/#fees"]', { element(el) { el.after('<a href="/blog/">Blog</a>', { html: true }); } })
    .on('footer.site a[href="/about/"]', { element(el) { el.before('<a href="/blog/">Blog</a> · ', { html: true }); } })
    .transform(res);
}
