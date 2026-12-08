import test from "node:test";
import assert from "node:assert/strict";

process.env.PORT = "0";
process.env.CORS_ORIGINS = "http://localhost:3000";
delete process.env.DATABASE_URL;
delete process.env.JWT_SECRET;

const { server } = await import("../src/server.js");
const address = await new Promise((resolve, reject) => {
  if (server.listening) return resolve(server.address());
  server.once("listening", () => resolve(server.address()));
  server.once("error", reject);
});
const base = `http://127.0.0.1:${address.port}`;

test("health endpoint reports starter mode without a database", async () => {
  const response = await fetch(`${base}/health`);
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.equal(body.service, "agromonitor-api");
  assert.equal(body.database, "not_configured");
});

test("farm data requires authentication", async () => {
  const response = await fetch(`${base}/v1/farms`);
  const body = await response.json();
  assert.equal(response.status, 401);
  assert.equal(body.error, "Authentication required");
});

test("unknown routes return 404", async () => {
  const response = await fetch(`${base}/not-a-route`);
  assert.equal(response.status, 404);
});

test.after(async () => {
  await new Promise((resolve) => server.close(resolve));
});
