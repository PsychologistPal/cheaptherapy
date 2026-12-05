// Cloudflare Pages middleware: keep *.pages.dev preview copies out of search results.
// Pages are indexable in their HTML; only the real domain cheaptherapy.ca should be indexed.
export async function onRequest(context) {
  const res = await context.next();
  const type = res.headers.get('content-type') || '';
  if (!type.includes('text/html')) return res;
  if (new URL(context.request.url).hostname.endsWith('cheaptherapy.ca')) return res;
  return new HTMLRewriter()
    .on('meta[name="robots"]', { element(el) { el.setAttribute('content', 'noindex,nofollow'); } })
    .transform(res);
}
