// /therapist/<id>/ for verified signups: serve the profile template with the right title and description.
import { liveListings } from '../_lib/listings.js';

export async function onRequestGet(context) {
  const res = await context.next();
  if (res.status !== 404) return res;
  const { env, request, params } = context;
  const id = String(params.id || '');
  let t;
  try { t = (await liveListings(env, request)).find((x) => x.id === id); } catch {}
  if (!t) return res;
  const tpl = await env.ASSETS.fetch(new URL('/therapist/', request.url));
  const where = t.city ? ` in ${t.city}` : ', online in Ontario';
  const title = `${t.name}, ${t.designation}${where} | Cheap Therapy`;
  const desc = `${t.summary || 'Registered Ontario therapist.'} Fees from $${t.feeLow} per session.`.slice(0, 300);
  const url = `https://cheaptherapy.ca/therapist/${id}/`;
  const set = (attr, val) => ({ element(el) { el.setAttribute(attr, val); } });
  return new HTMLRewriter()
    .on('title', { element(el) { el.setInnerContent(title); } })
    .on('meta[name="description"]', set('content', desc))
    .on('meta[name="robots"]', set('content', 'index,follow'))
    .on('meta[property="og:title"]', set('content', title))
    .on('meta[property="og:description"]', set('content', desc))
    .on('meta[property="og:url"]', set('content', url))
    .on('link[rel="canonical"]', set('href', url))
    .transform(new Response(tpl.body, { status: 200, headers: tpl.headers }));
}
