import { boundedFetch } from "./http.js";
import { reserveHerascrape } from "./guards.js";

export function instagramShortcode(url) {
  const match = url.pathname.match(/^\/(?:reel|p|tv)\/([A-Za-z0-9_-]{1,64})\/?$/);
  return match?.[1] || null;
}

export function herascrapeReady(env) {
  return env?.HERASCRAPE_ENABLED === "true"
    && typeof env.HERASCRAPE_API_KEY === "string" && !!env.HERASCRAPE_API_KEY.trim()
    && !!env.REQUEST_GUARD;
}

export function allowedMedia(value) {
  try {
    const url = new URL(value);
    return url.protocol === "https:" && !url.username && !url.password
      && (!url.port || url.port === "443")
      && ["cdninstagram.com", "fbcdn.net"].some(host => url.hostname === host || url.hostname.endsWith("." + host));
  } catch { return false; }
}

const unavailable = () => ({ http: 503, code: "media_source_unavailable",
  error: "A media lookup service is temporarily unavailable. Retry later or upload a saved file." });

export async function resolveHerascrape(shortcode, env, { signal, deadline }) {
  if (!herascrapeReady(env) || !shortcode) return null;
  if (signal?.aborted) return { http: 499, code: "cancelled", error: "Media lookup cancelled." };
  // Reserve time for the guard and the entire API body, never just the headers.
  if (deadline - Date.now() < 15000) return unavailable();
  try {
    const reservation = await reserveHerascrape(env, signal);
    // Reservations are never refunded: cancellation/timeout may still be billed.
    if (signal?.aborted) return { http: 499, code: "cancelled", error: "Media lookup cancelled." };
    if (!reservation?.allowed) return unavailable();
    const timeout = Math.min(10000, deadline - Date.now() - 1000);
    if (timeout <= 0) return unavailable();
    const { response, bytes } = await boundedFetch("https://api.herascrape.com/posts/" + shortcode, {
      maximum: 2 * 1024 * 1024, timeout, maxRedirects: 0,
      allowUrl: url => url.origin === "https://api.herascrape.com",
      options: { signal, headers: { "X-Api-Key": env.HERASCRAPE_API_KEY.trim(), Accept: "application/json" } },
    });
    if (signal?.aborted) return { http: 499, code: "cancelled", error: "Media lookup cancelled." };
    if ([403, 404].includes(response.status)) return { http: 404, code: "no_playable_video",
      error: "Playable public media is unavailable for this post. Upload a saved video or try another public Reel." };
    if (!response.ok) return unavailable();
    const body = JSON.parse(new TextDecoder().decode(bytes));
    const data = body?.data;
    if (body?.status !== "success" || Number(data?.media_type) !== 2 || data?.user?.is_private === true) return {
      http: 404, code: "no_playable_video", error: "No playable public video was returned. Upload a saved video or try another public Reel." };
    const versions = Array.isArray(data.video_versions) ? data.video_versions : [];
    const candidates = versions.filter(item => typeof item?.url === "string" && allowedMedia(item.url));
    // Prefer moderate resolution when supplied, rather than the largest transfer.
    candidates.sort((a, b) => (Number(a.width) * Number(a.height) || Infinity) - (Number(b.width) * Number(b.height) || Infinity));
    if (!candidates.length) return { http: 404, code: "no_playable_video",
      error: "No supported media URL was returned. Upload a saved video or try another public Reel." };
    return { videoUrl: candidates[0].url, type: "video", caption: "", title: "" };
  } catch {
    // Do not expose upstream bodies, identifiers, signed URLs or credentials.
    return signal?.aborted ? { http: 499, code: "cancelled", error: "Media lookup cancelled." } : unavailable();
  }
}
