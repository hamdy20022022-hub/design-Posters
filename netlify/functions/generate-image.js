const handler = require("../../api/generate-image.js");

exports.handler = async function (event) {
  const headers = event.headers || {};
  const query = event.queryStringParameters || {};
  let body = {};
  if (event.body) {
    try {
      const raw = event.isBase64Encoded
        ? Buffer.from(event.body, "base64").toString("utf8")
        : event.body;
      body = typeof raw === "string" ? JSON.parse(raw || "{}") : raw;
    } catch {
      return {
        statusCode: 400,
        headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
        body: JSON.stringify({ error: "Invalid JSON request body" })
      };
    }
  }

  const req = {
    method: event.httpMethod || "GET",
    headers,
    query,
    body
  };
  let statusCode = 200;
  const responseHeaders = {};
  let responseBody = "";

  const res = {
    setHeader(name, value) {
      responseHeaders[name] = value;
      return this;
    },
    status(code) {
      statusCode = code;
      return this;
    },
    json(value) {
      responseHeaders["Content-Type"] = "application/json; charset=utf-8";
      responseBody = JSON.stringify(value);
      return this.finish();
    },
    end(value = "") {
      responseBody = typeof value === "string" ? value : JSON.stringify(value);
      return this.finish();
    },
    finish() {
      return {
        statusCode,
        headers: responseHeaders,
        body: responseBody
      };
    }
  };

  try {
    await handler(req, res);
    return res.finish();
  } catch (error) {
    return {
      statusCode: 502,
      headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
      body: JSON.stringify({ error: "Server function failed", detail: String(error.message || error) })
    };
  }
};
