-- Tables
CREATE TABLE tenants (
  id   SERIAL PRIMARY KEY,
  name TEXT NOT NULL
);

CREATE TABLE glossary (
  id          SERIAL PRIMARY KEY,
  tenant_id   INT NOT NULL REFERENCES tenants(id),
  term        TEXT NOT NULL,
  translation TEXT NOT NULL
);

-- Ordinary user for the app
CREATE ROLE tqa_app LOGIN PASSWORD 'tqa_app';
GRANT SELECT, INSERT, UPDATE, DELETE ON glossary TO tqa_app;
GRANT USAGE ON SEQUENCE glossary_id_seq TO tqa_app;

-- Each tenant sees only its own rows
ALTER TABLE glossary ENABLE ROW LEVEL SECURITY;
CREATE POLICY tenant_only ON glossary
USING (tenant_id = NULLIF(current_setting('app.tenant_id', true), '')::int);

-- Sample data
INSERT INTO tenants (name) VALUES ('Acme'), ('Globex');
INSERT INTO glossary (tenant_id, term, translation) VALUES
  (1, 'stakeholder', 'interesado'),
  (1, 'risk', 'riesgo'),
  (2, 'stakeholder', 'parte interesada');