// Cloudflare Pages Function: POST /api/therapist-signup
// Stores therapist profile submissions in the KV namespace bound as LEADS (Pages project > Settings > Bindings).
const TEXT = ['name', 'pronouns', 'designation', 'college', 'registration', 'supervisor', 'gender', 'summary',
  'spec1', 'spec2', 'spec3', 'faith', 'feeLow', 'feeHigh', 'standardFee', 'couplesFee', 'lowCostSpots', 'sessionLength',
  'city', 'address', 'hours', 'freeConsult', 'email', 'phone', 'website', 'bookingUrl', 'referredBy', 'confirm', 'yearsInPractice', 'education', 'insurersText'];
const LISTS = ['issues', 'approaches', 'ages', 'sessionTypes', 'communities', 'languages', 'formats', 'payment'];

export async function onRequestPost({ request, env, waitUntil }) {
  if (!env.LEADS) return json({ ok: false, error: 'not_configured' }, 503);
  const raw = await request.text();
  if (raw.length > 3000000) return json({ ok: false, error: 'too_large' }, 413);
  let data;
  try { data = JSON.parse(raw); } catch { return json({ ok: false, error: 'bad_request' }, 400); }
  if (data.hp) return json({ ok: true }); // honeypot: bots fill the hidden field
  const p = {};
  for (const k of TEXT) p[k] = String(data[k] ?? '').trim().slice(0, 300);
  p.bio = String(data.bio ?? '').trim().slice(0, 2500);
  for (const k of LISTS) p[k] = [].concat(data[k] ?? []).map((v) => String(v).slice(0, 80)).slice(0, 60);
  if (!p.name || !p.registration || !p.bio || !p.feeLow || p.confirm !== 'yes' || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(p.email)) {
    return json({ ok: false, error: 'missing_fields' }, 400);
  }
  const m = /^data:image\/(jpeg|png|webp);base64,([A-Za-z0-9+/=]+)$/.exec(String(data.photoData || ''));
  if (!m) return json({ ok: false, error: 'photo_required' }, 400);
  const bytes = Uint8Array.from(atob(m[2]), (c) => c.charCodeAt(0));
  if (bytes.length > 2000000) return json({ ok: false, error: 'photo_too_large' }, 413);
  p.receivedAt = new Date().toISOString();
  p.ref = crypto.randomUUID(); // also sent to Stripe as client_reference_id, to match the payment to this profile
  const id = `${p.receivedAt}:${p.ref}`;
  p.photoKey = `photo:${id}`;
  await env.LEADS.put(p.photoKey, bytes, { metadata: { contentType: `image/${m[1]}`, name: p.name } });
  await env.LEADS.put(`profile:${id}`, JSON.stringify(p));
  // Email the site owner through the cheaptherapy-notify Worker (service binding NOTIFY), without delaying the reply.
  if (env.NOTIFY) {
    waitUntil(env.NOTIFY.fetch('https://notify.internal/', { method: 'POST', body: JSON.stringify(p) }).catch(() => {}));
  }
  return json({ ok: true, ref: p.ref });
}

function json(body, status = 200) {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } });
}
