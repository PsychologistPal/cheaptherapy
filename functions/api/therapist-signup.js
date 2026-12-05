// Cloudflare Pages Function: POST /api/therapist-signup
// Stores listing requests in the KV namespace bound as LEADS (Pages project > Settings > Bindings).
const FIELDS = ['name', 'email', 'college', 'registration', 'city', 'fee'];

export async function onRequestPost({ request, env }) {
  if (!env.LEADS) return json({ ok: false, error: 'not_configured' }, 503);
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, error: 'bad_request' }, 400);
  }
  if (data.website) return json({ ok: true }); // honeypot: bots fill the hidden field
  const lead = {};
  for (const k of FIELDS) lead[k] = String(data[k] || '').trim().slice(0, 200);
  if (!lead.name || !lead.registration || !lead.city || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(lead.email)) {
    return json({ ok: false, error: 'missing_fields' }, 400);
  }
  lead.receivedAt = new Date().toISOString();
  const key = `lead:${lead.receivedAt}:${crypto.randomUUID()}`;
  await env.LEADS.put(key, JSON.stringify(lead));
  return json({ ok: true });
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });
}
