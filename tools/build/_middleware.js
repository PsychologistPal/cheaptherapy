// The site is closed for now. Set this to false and push to bring everything back as it was.
const CLOSED = true;

// Cloudflare Pages middleware: keep *.pages.dev preview copies out of search results.
// Pages are indexable in their HTML; only the real domain cheaptherapy.ca should be indexed.
export async function onRequest(context) {
  if (CLOSED) return closed(new URL(context.request.url).pathname);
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

function closed(path) {
  const headers = { 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' };
  if (path === '/robots.txt') return new Response('User-agent: *\nAllow: /\n', { headers });
  if (path.startsWith('/api/')) return new Response('{"ok":false,"error":"closed"}', { status: 410, headers: { ...headers, 'Content-Type': 'application/json' } });
  return new Response(`<!doctype html><html lang="en-CA"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Cheap Therapy is closed</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#DFECFC;color:#0F2A52;font:18px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}main{max-width:560px;margin:24px;padding:40px;background:#fff;border-radius:8px}h1{font:600 36px/1.2 Georgia,serif;margin:0 0 16px}p{margin:0 0 16px}p:last-child{margin:0}a{color:#1F5FD6;font-weight:600}</style></head>
<body><main><h1>Cheap Therapy is closed</h1><p>This directory is not operating, and we are not accepting therapist listings.</p>
<p><strong>Looking for help in Ontario?</strong> ConnexOntario can tell you about mental health services near you, day or night: <a href="tel:18665312600">1-866-531-2600</a> or <a href="https://www.connexontario.ca/">connexontario.ca</a>.</p>
<p>If you are in crisis or thinking about suicide, call or text <a href="tel:988">9-8-8</a> any time. In an emergency, call <a href="tel:911">911</a>.</p></main></body></html>`, { status: 410, headers: { ...headers, 'Content-Type': 'text/html; charset=utf-8' } });
}
