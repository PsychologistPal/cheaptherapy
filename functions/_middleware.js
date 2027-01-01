// Cloudflare Pages middleware: keep *.pages.dev preview copies out of search results.
// Pages are indexable in their HTML; only the real domain cheaptherapy.ca should be indexed.
export async function onRequest(context) {
  const res = await context.next();
  if (new URL(context.request.url).pathname.startsWith('/assets/video/') && res.status === 200) return ranged(context.request, res);
  const type = res.headers.get('content-type') || '';
  if (!type.includes('text/html')) return res;
  if (new URL(context.request.url).hostname.endsWith('cheaptherapy.ca')) return res;
  return new HTMLRewriter()
    .on('meta[name="robots"]', { element(el) { el.setAttribute('content', 'noindex,nofollow'); } })
    .transform(res);
}

// Safari only plays video from servers that answer byte ranges, and Pages assets don't.
async function ranged(request, res) {
  const headers = new Headers(res.headers);
  headers.set('Accept-Ranges', 'bytes');
  const m = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get('range') || '');
  if (!m || (!m[1] && !m[2]) || request.method !== 'GET') return new Response(res.body, { status: 200, headers });
  const all = await res.arrayBuffer(), size = all.byteLength;
  const start = m[1] ? Number(m[1]) : Math.max(0, size - Number(m[2]));
  const end = m[1] && m[2] ? Math.min(Number(m[2]), size - 1) : size - 1;
  headers.delete('Content-Length');
  if (start > end) { headers.set('Content-Range', `bytes */${size}`); return new Response(null, { status: 416, headers }); }
  headers.set('Content-Range', `bytes ${start}-${end}/${size}`);
  return new Response(all.slice(start, end + 1), { status: 206, headers });
}
