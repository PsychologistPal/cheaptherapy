// GET /data/therapists.json: verified listings from signups, plus the static file.
// Sample profiles are dropped once 3 or more real therapists are live.
import { liveListings } from '../_lib/listings.js';

export async function onRequestGet(context) {
  const { env, request } = context;
  let base = [];
  try { const r = await context.next(); if (r.ok) base = await r.json(); } catch {}
  let live = [];
  try { live = await liveListings(env, request); } catch {}
  const real = base.filter((t) => !t.sample).concat(live);
  const out = real.length >= 3 ? real : real.concat(base.filter((t) => t.sample));
  return new Response(JSON.stringify(out), {
    headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'public, max-age=60' },
  });
}
