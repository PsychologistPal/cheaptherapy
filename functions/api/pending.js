// GET /api/pending: signups waiting for registration checks, for the daily verification task.
// Only fields that appear on the public register or the public profile anyway. No email, phone or photo.
import { review, signups } from '../_lib/listings.js';

export async function onRequestGet({ env, request }) {
  const rv = await review(env, request);
  const done = { ...(rv.approved || {}), ...(rv.rejected || {}) };
  const out = (await signups(env)).filter((s) => !done[s.ref]).map((s) => ({
    ref: s.ref, receivedAt: s.receivedAt, name: s.p.name, designation: s.p.designation, college: s.p.college,
    registration: s.p.registration, supervisor: s.p.supervisor, city: s.p.city,
    hasPhoto: !!s.p.photoKey, hasBio: !!s.p.bio, feeLow: s.p.feeLow,
  }));
  return new Response(JSON.stringify({ count: out.length, pending: out, approvedCount: Object.keys(rv.approved || {}).length }), {
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', 'X-Robots-Tag': 'noindex' },
  });
}
