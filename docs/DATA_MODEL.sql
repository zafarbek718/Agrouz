-- AgroMonitor initial PostgreSQL schema proposal.
-- Apply only after legal/privacy review and database provisioning.
-- All identifiers are UUIDs. Store timestamps in UTC.
-- This schema does not create or imply access to any external government data.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  phone_e164 TEXT UNIQUE NOT NULL,
  display_name TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'pending'
    CHECK (status IN ('pending', 'active', 'blocked')),
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS farms (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  region TEXT NOT NULL,
  district TEXT NOT NULL,
  external_registry_id TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS farm_memberships (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID NOT NULL REFERENCES users(id) ON DELETE RESTRICT,
  farm_id UUID NOT NULL REFERENCES farms(id) ON DELETE RESTRICT,
  role TEXT NOT NULL CHECK (role IN ('owner', 'manager', 'viewer')),
  verified_by TEXT,
  verified_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (user_id, farm_id)
);

CREATE TABLE IF NOT EXISTS receiving_points (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name TEXT NOT NULL,
  region TEXT NOT NULL,
  district TEXT NOT NULL,
  address TEXT,
  external_source TEXT,
  external_id TEXT,
  active BOOLEAN NOT NULL DEFAULT TRUE,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS contracts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  farm_id UUID NOT NULL REFERENCES farms(id) ON DELETE RESTRICT,
  crop TEXT NOT NULL CHECK (crop IN ('cotton', 'wheat')),
  season TEXT NOT NULL,
  contract_number TEXT,
  contracted_kg NUMERIC(14,2) NOT NULL CHECK (contracted_kg >= 0),
  source_name TEXT NOT NULL DEFAULT 'manual_demo',
  source_record_id TEXT,
  source_updated_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS deliveries (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  farm_id UUID NOT NULL REFERENCES farms(id) ON DELETE RESTRICT,
  contract_id UUID REFERENCES contracts(id) ON DELETE RESTRICT,
  receiving_point_id UUID REFERENCES receiving_points(id) ON DELETE RESTRICT,
  crop TEXT NOT NULL CHECK (crop IN ('cotton', 'wheat')),
  delivered_kg NUMERIC(14,2) NOT NULL CHECK (delivered_kg > 0),
  delivered_at TIMESTAMPTZ NOT NULL,
  receipt_number TEXT,
  status TEXT NOT NULL DEFAULT 'recorded'
    CHECK (status IN ('recorded', 'verified', 'rejected', 'corrected')),
  source_name TEXT NOT NULL DEFAULT 'manual_demo',
  source_record_id TEXT,
  source_updated_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit_logs (
  id BIGSERIAL PRIMARY KEY,
  actor_user_id UUID REFERENCES users(id) ON DELETE SET NULL,
  action TEXT NOT NULL,
  entity_type TEXT NOT NULL,
  entity_id UUID,
  details JSONB NOT NULL DEFAULT '{}'::jsonb,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_memberships_user ON farm_memberships(user_id);
CREATE INDEX IF NOT EXISTS idx_memberships_farm ON farm_memberships(farm_id);
CREATE INDEX IF NOT EXISTS idx_contracts_farm_crop ON contracts(farm_id, crop, season);
CREATE INDEX IF NOT EXISTS idx_deliveries_farm_date ON deliveries(farm_id, delivered_at DESC);
CREATE INDEX IF NOT EXISTS idx_deliveries_contract ON deliveries(contract_id);
CREATE INDEX IF NOT EXISTS idx_audit_entity ON audit_logs(entity_type, entity_id, created_at DESC);
