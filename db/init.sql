CREATE TABLE IF NOT EXISTS checks (
    id BIGSERIAL PRIMARY KEY,
    url TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('UP', 'DOWN')),
    status_code INTEGER,
    response_ms INTEGER NOT NULL,
    error_type TEXT,
    checked_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_checks_url_checked_at
    ON checks (url, checked_at DESC);
