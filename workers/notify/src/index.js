import { EmailMessage } from "cloudflare:email";

// Base64 for UTF-8 text (subject and body may contain non-ASCII names).
function b64(s) {
  const bytes = new TextEncoder().encode(s);
  let bin = "";
  for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin);
}

const ORDER = ["name", "pronouns", "designation", "college", "registration", "supervisor", "yearsInPractice", "education",
  "email", "phone", "website", "bookingUrl", "city", "address", "formats", "feeLow", "feeHigh", "standardFee", "couplesFee",
  "lowCostSpots", "sessionLength", "freeConsult", "payment", "insurersText", "issues", "spec1", "spec2", "spec3",
  "approaches", "ages", "sessionTypes", "communities", "languages", "faith", "gender", "summary", "bio", "referredBy",
  "receivedAt", "photoKey"];

export default {
  async fetch(request, env) {
    if (request.method !== "POST") return new Response("ok");
    if (!env.NOTIFY_TO) return new Response("NOTIFY_TO not set", { status: 500 });
    const p = await request.json();
    const keys = ORDER.concat(Object.keys(p).filter((k) => !ORDER.includes(k)));
    const lines = keys
      .filter((k) => p[k] !== undefined && p[k] !== "" && !(Array.isArray(p[k]) && !p[k].length))
      .map((k) => `${k}: ${Array.isArray(p[k]) ? p[k].join(", ") : p[k]}`);
    const text = "New therapist signup on cheaptherapy.ca\r\n\r\n" + lines.join("\r\n") +
      "\r\n\r\nNext: check the Stripe payment, verify the registration on the college register, then publish the profile." +
      "\r\nThe photo is in Cloudflare > Workers KV > cheaptherapy-leads under the photoKey above.\r\n";
    const subject = `New Cheap Therapy signup: ${p.name || "therapist"}`.replace(/[\r\n]+/g, " ");
    const raw = [
      `From: Cheap Therapy <${env.NOTIFY_FROM}>`,
      `To: <${env.NOTIFY_TO}>`,
      p.email ? `Reply-To: <${String(p.email).replace(/[\r\n<>]/g, "")}>` : null,
      `Subject: =?UTF-8?B?${b64(subject)}?=`,
      `Date: ${new Date().toUTCString()}`,
      `Message-ID: <${crypto.randomUUID()}@cheaptherapy.ca>`,
      "MIME-Version: 1.0",
      "Content-Type: text/plain; charset=UTF-8",
      "Content-Transfer-Encoding: base64",
      "",
      b64(text).replace(/.{76}/g, "$&\r\n"),
    ].filter((l) => l !== null).join("\r\n");
    await env.SEND.send(new EmailMessage(env.NOTIFY_FROM, env.NOTIFY_TO, raw));
    return new Response("sent");
  },
};
