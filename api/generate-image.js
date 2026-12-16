const ALLOWED_MODEL_PATHS = new Set([
  "kling-image/v4.0/edit",
  "kling-image/v4.0/text-to-image"
]);
const API_BASE = "https://api.higgsfield.ai";
const ALLOWED_TYPES = new Set(["image/jpeg", "image/png", "image/webp"]);
function auth() {
  const credentials = (process.env.HF_CREDENTIALS || "").trim();
  return credentials ? { Authorization: `Key ${credentials}` } : null;
}
module.exports = async function handler(req, res) {
  res.setHeader("Cache-Control", "no-store");
  if (req.method === "GET" && req.query?.health === "1") {
    const raw = (process.env.HF_CREDENTIALS || "").trim();
    const parts = raw.split(":");
    const pairFormat = parts.length === 2 && parts.every(part => part.trim().length > 0);
    const singleKeyFormat = raw.length > 0 && !raw.includes(":") && !/\s/.test(raw);
    return res.status(200).json({ configured: raw.length > 0, credentialFormatValid: pairFormat || singleKeyFormat });
  }
  if (req.method !== "POST") return res.status(405).json({ error: "Method not allowed" });
  const authorization = auth();
  if (!authorization) return res.status(503).json({ error: "Higgsfield API is not configured. Set HF_CREDENTIALS in the server environment." });
  const body = req.body || {};
  try {
    if (body.action === "health") {
      const raw = (process.env.HF_CREDENTIALS || "").trim();
      const parts = raw.split(":");
      const pairFormat = parts.length === 2 && parts.every(part => part.trim().length > 0);
      const singleKeyFormat = raw.length > 0 && !raw.includes(":") && !/\s/.test(raw);
      return res.status(200).json({
        configured: raw.length > 0,
        credentialFormatValid: pairFormat || singleKeyFormat,
        message: raw.length === 0 ? "HF_CREDENTIALS is missing" : (pairFormat ? "Legacy KEY_ID:KEY_SECRET format detected" : singleKeyFormat ? "Complete API key format detected" : "Credential format is not recognized")
      });
    }
    if (body.action === "upload-url") {
      const contentType = String(body.content_type || "");
      if (!ALLOWED_TYPES.has(contentType)) return res.status(400).json({ error: "Unsupported image type" });
      const r = await fetch(`${API_BASE}/files/generate-upload-url`, {
        method: "POST",
        headers: { ...authorization, "Content-Type": "application/json" },
        body: JSON.stringify({ content_type: contentType })
      });
      return res.status(r.status).json(await r.json());
    }
    if (body.action === "status") {
      const id = String(body.request_id || "");
      if (!/^[A-Za-z0-9_-]{8,128}$/.test(id)) return res.status(400).json({ error: "Invalid request_id" });
      const r = await fetch(`${API_BASE}/requests/${encodeURIComponent(id)}/status`, { headers: authorization });
      return res.status(r.status).json(await r.json());
    }
    if (body.action === "generate") {
      const model = String(body.model || "kling-image/v4.0/edit");
      if (!ALLOWED_MODEL_PATHS.has(model)) return res.status(400).json({ error: "Unsupported model" });
      const prompt = String(body.prompt || "").trim();
      if (!prompt || prompt.length > 50000) return res.status(400).json({ error: "Prompt must contain 1–50000 characters" });
      const aspect = String(body.aspect_ratio || "1:1");
      if (!["1:1", "4:5", "9:16", "16:9", "4:3", "3:4", "3:2", "2:3", "21:9", "auto"].includes(aspect)) return res.status(400).json({ error: "Unsupported aspect ratio" });
      const resolution = String(body.resolution || "2k");
      if (!["2k", "4k", "8k"].includes(resolution)) return res.status(400).json({ error: "Unsupported resolution" });
      const imageUrls = Array.isArray(body.image_urls) ? body.image_urls : [];
      if (model.endsWith("/edit") && (imageUrls.length < 1 || imageUrls.length > 10)) return res.status(400).json({ error: "Edit generation requires 1–10 reference images" });
      for (const value of imageUrls) {
        try { const u = new URL(value); if (u.protocol !== "https:") throw new Error(); }
        catch { return res.status(400).json({ error: "Reference images must use HTTPS URLs" }); }
      }
      const payload = { prompt, resolution, aspect_ratio: aspect };
      if (imageUrls.length) payload.image_urls = imageUrls;
      const r = await fetch(`${API_BASE}/${model}`, {
        method: "POST",
        headers: { ...authorization, "Content-Type": "application/json" },
        body: JSON.stringify(payload)
      });
      return res.status(r.status).json(await r.json());
    }
    return res.status(400).json({ error: "Unknown action" });
  } catch (error) {
    return res.status(502).json({ error: "Higgsfield API request failed", detail: String(error.message || error) });
  }
};
