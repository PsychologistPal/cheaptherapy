// GET /api/photo/<ref>: profile photo, only for approved listings.
import { review } from '../../_lib/listings.js';

export async function onRequestGet({ env, request, params }) {
  const ref = String(params.ref || '');
  const rv = await review(env, request);
  if (!env.LEADS || !(rv.approved || {})[ref]) return new Response('Not found', { status: 404 });
  const page = await env.LEADS.list({ prefix: 'photo:' });
  let key = page.keys.find((k) => k.name.endsWith(':' + ref));
  let cursor = page.list_complete ? null : page.cursor;
  while (!key && cursor) {
    const next = await env.LEADS.list({ prefix: 'photo:', cursor });
    key = next.keys.find((k) => k.name.endsWith(':' + ref));
    cursor = next.list_complete ? null : next.cursor;
  }
  if (!key) return new Response('Not found', { status: 404 });
  const { value, metadata } = await env.LEADS.getWithMetadata(key.name, 'arrayBuffer');
  if (!value) return new Response('Not found', { status: 404 });
  return new Response(value, { headers: { 'Content-Type': (metadata && metadata.contentType) || 'image/jpeg', 'Cache-Control': 'public, max-age=86400' } });
}
