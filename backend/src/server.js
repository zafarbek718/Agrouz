import express from "express";
import helmet from "helmet";
import cors from "cors";
import rateLimit from "express-rate-limit";
import jwt from "jsonwebtoken";
import pg from "pg";

const { Pool } = pg;
const app = express();
const port = Number(process.env.PORT || 3000);
const allowedOrigins = (process.env.CORS_ORIGINS || "")
  .split(",").map((v) => v.trim()).filter(Boolean);
const pool = process.env.DATABASE_URL
  ? new Pool({
      connectionString: process.env.DATABASE_URL,
      ssl: process.env.NODE_ENV === "production" ? { rejectUnauthorized: true } : undefined,
      max: 5,
      idleTimeoutMillis: 30000,
      connectionTimeoutMillis: 5000
    })
  : null;

app.disable("x-powered-by");
app.use(helmet());
app.use(cors({
  origin(origin, callback) {
    if (!origin || allowedOrigins.includes(origin)) return callback(null, true);
    return callback(new Error("Origin not allowed by CORS"));
  },
  methods: ["GET"],
  allowedHeaders: ["Content-Type", "Authorization"]
}));
app.use(express.json({ limit: "32kb" }));
app.use(rateLimit({ windowMs: 60_000, limit: 60, standardHeaders: "draft-8", legacyHeaders: false }));

function requireAuth(req, res, next) {
  const header = req.get("authorization") || "";
  const token = header.startsWith("Bearer ") ? header.slice(7) : "";
  if (!token || !process.env.JWT_SECRET || process.env.JWT_SECRET.length < 32) {
    return res.status(401).json({ error: "Authentication required" });
  }
  try {
    const claims = jwt.verify(token, process.env.JWT_SECRET, {
      algorithms: ["HS256"],
      issuer: "agromonitor-auth"
    });
    if (!claims.sub) return res.status(401).json({ error: "Invalid session" });
    req.userId = claims.sub;
    return next();
  } catch {
    return res.status(401).json({ error: "Invalid or expired session" });
  }
}

function requireDatabase(_req, res, next) {
  if (!pool) return res.status(503).json({ error: "Database is not configured" });
  return next();
}

async function farmAccess(req, res, next) {
  try {
    const result = await pool.query(
      `SELECT f.id, f.name, f.region, f.district, fm.role
       FROM farms f
       JOIN farm_memberships fm ON fm.farm_id = f.id
       JOIN users u ON u.id = fm.user_id
       WHERE fm.user_id = $1 AND fm.farm_id = $2 AND u.status = 'active'
       LIMIT 1`,
      [req.userId, req.params.farmId]
    );
    if (!result.rowCount) return res.status(404).json({ error: "Farm not found" });
    req.farm = result.rows[0];
    return next();
  } catch {
    return res.status(500).json({ error: "Could not verify farm access" });
  }
}

app.get("/health", async (_req, res) => {
  let database = "not_configured";
  if (pool) {
    try {
      await pool.query("SELECT 1");
      database = "connected";
    } catch {
      database = "unavailable";
    }
  }
  res.status(database === "unavailable" ? 503 : 200).json({
    status: database === "unavailable" ? "degraded" : "ok",
    service: "agromonitor-api",
    database,
    authentication: "external_issuer_required",
    integrations: "not_configured"
  });
});

app.get("/v1/me", requireAuth, requireDatabase, async (req, res) => {
  try {
    const result = await pool.query(
      "SELECT id, phone_e164, display_name, status FROM users WHERE id = $1 LIMIT 1",
      [req.userId]
    );
    if (!result.rowCount || result.rows[0].status !== "active") {
      return res.status(404).json({ error: "Active user not found" });
    }
    return res.json({ user: result.rows[0] });
  } catch {
    return res.status(500).json({ error: "Could not load profile" });
  }
});

app.get("/v1/farms", requireAuth, requireDatabase, async (req, res) => {
  try {
    const result = await pool.query(
      `SELECT f.id, f.name, f.region, f.district, fm.role
       FROM farms f JOIN farm_memberships fm ON fm.farm_id = f.id
       JOIN users u ON u.id = fm.user_id
       WHERE fm.user_id = $1 AND u.status = 'active'
       ORDER BY f.name LIMIT 100`,
      [req.userId]
    );
    return res.json({ farms: result.rows });
  } catch {
    return res.status(500).json({ error: "Could not load farms" });
  }
});

app.get("/v1/farms/:farmId/contracts", requireAuth, requireDatabase, farmAccess, async (req, res) => {
  try {
    const result = await pool.query(
      `SELECT id, crop, season, contract_number, contracted_kg,
              source_name, source_updated_at, created_at
       FROM contracts WHERE farm_id = $1 ORDER BY season DESC, crop LIMIT 200`,
      [req.farm.id]
    );
    return res.json({ farm: req.farm, contracts: result.rows });
  } catch {
    return res.status(500).json({ error: "Could not load contracts" });
  }
});

app.get("/v1/farms/:farmId/deliveries", requireAuth, requireDatabase, farmAccess, async (req, res) => {
  const limit = Math.min(Math.max(Number.parseInt(req.query.limit || "50", 10) || 50, 1), 100);
  const offset = Math.max(Number.parseInt(req.query.offset || "0", 10) || 0, 0);
  try {
    const result = await pool.query(
      `SELECT d.id, d.crop, d.delivered_kg, d.delivered_at, d.receipt_number,
              d.status, d.source_name, d.source_updated_at,
              rp.name AS receiving_point_name
       FROM deliveries d
       LEFT JOIN receiving_points rp ON rp.id = d.receiving_point_id
       WHERE d.farm_id = $1
       ORDER BY d.delivered_at DESC
       LIMIT $2 OFFSET $3`,
      [req.farm.id, limit, offset]
    );
    return res.json({ farm: req.farm, deliveries: result.rows, page: { limit, offset } });
  } catch {
    return res.status(500).json({ error: "Could not load deliveries" });
  }
});

app.use((_req, res) => res.status(404).json({ error: "Not found" }));
app.use((error, _req, res, _next) => {
  if (error?.message === "Origin not allowed by CORS") {
    return res.status(403).json({ error: "Origin not allowed" });
  }
  return res.status(500).json({ error: "Internal server error" });
});

const server = app.listen(port, "0.0.0.0", () => {
  console.log(`AgroMonitor API listening on port ${port}`);
});
async function shutdown() {
  server.close();
  if (pool) await pool.end();
}
process.on("SIGTERM", shutdown);
process.on("SIGINT", shutdown);

export { server };
