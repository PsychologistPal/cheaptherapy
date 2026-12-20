// Shared helpers: turn verified signups (stored in KV "LEADS") into public directory listings.
// A signup is public only when its ref is in /data/review.json "approved" (written by the daily verification task).

export async function review(env, request) {
  try {
    const r = await env.ASSETS.fetch(new URL('/data/review.json', request.url));
    if (r.ok) return await r.json();
  } catch {}
  return { approved: {}, rejected: {} };
}

// All signups, newest first: [{key, ref, receivedAt, p}]
export async function signups(env) {
  if (!env.LEADS) return [];
  const out = [];
  let cursor;
  do {
    const page = await env.LEADS.list({ prefix: 'profile:', cursor });
    for (const k of page.keys) {
      const p = await env.LEADS.get(k.name, 'json');
      if (p && p.ref) out.push({ key: k.name, ref: p.ref, receivedAt: p.receivedAt, p });
    }
    cursor = page.list_complete ? null : page.cursor;
  } while (cursor);
  out.sort((a, b) => String(b.receivedAt).localeCompare(String(a.receivedAt)));
  return out;
}

const num = (v) => { const n = parseFloat(String(v ?? '').replace(/[^0-9.]/g, '')); return Number.isFinite(n) ? n : undefined; };
const yes = (v) => /^(y|yes|true|on|1)/i.test(String(v ?? ''));
const slug = (s) => String(s || '').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);

export function listingId(p) { return `${slug(p.name) || 'therapist'}-${String(p.ref).slice(0, 6)}`; }

// Same shape as data/therapists.json entries. Only fields meant for the public profile.
export function toListing(p) {
  const designation = p.designation || '';
  return {
    active: true,
    id: listingId(p),
    ref: p.ref,
    name: p.name, pronouns: p.pronouns || '', designation, college: p.college || '', registration: p.registration || '',
    supervised: /qualifying|student/i.test(designation) || !!p.supervisor, supervisor: p.supervisor || '',
    yearsInPractice: num(p.yearsInPractice), education: p.education || '', gender: p.gender || '',
    summary: p.summary || '', bio: p.bio || '',
    specialties: [p.spec1, p.spec2, p.spec3].filter(Boolean), faith: p.faith && p.faith !== 'None' ? p.faith : '',
    feeLow: num(p.feeLow), feeHigh: num(p.feeHigh), standardFee: num(p.standardFee), couplesFee: num(p.couplesFee),
    lowCostSpots: num(p.lowCostSpots), sessionLength: num(p.sessionLength) || 50,
    city: p.city || '', address: p.address || '', hours: p.hours || '', freeConsult: yes(p.freeConsult),
    email: p.email || '', phone: p.phone || '', website: p.website || '', bookingUrl: p.bookingUrl || '',
    insurers: String(p.insurersText || '').split(/[,;\n]/).map((s) => s.trim()).filter(Boolean),
    issues: p.issues || [], approaches: p.approaches || [], ages: p.ages || [], sessionTypes: p.sessionTypes || [],
    communities: p.communities || [], languages: p.languages || [], formats: p.formats || [], payment: p.payment || [],
    photo: `/api/photo/${encodeURIComponent(p.ref)}`,
    verifiedRegistration: true,
  };
}

export async function liveListings(env, request) {
  const rv = await review(env, request);
  const ok = rv.approved || {};
  const seen = new Set();
  const out = [];
  for (const s of await signups(env)) {
    if (!ok[s.ref]) continue;
    // a therapist who resubmits keeps only their newest approved profile
    const who = `${String(s.p.registration).trim().toLowerCase()}|${String(s.p.college).toLowerCase()}`;
    if (seen.has(who)) continue;
    seen.add(who);
    out.push(toListing(s.p));
  }
  return out;
}
