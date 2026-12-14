-- Phase 5F-A review artifact only.
-- Do not execute against production until the active Alembic lineage,
-- current head, and existing schema have been independently verified.

BEGIN;

ALTER TABLE engineers
    ADD CONSTRAINT uq_engineers_company_engineer
    UNIQUE (company_id, engineer_id);

CREATE TABLE engineer_site_transfer_requests (
    transfer_request_id UUID NOT NULL,
    engineer_id UUID NOT NULL,
    company_id UUID NOT NULL,
    source_site_id UUID NOT NULL,
    destination_site_id UUID NOT NULL,
    requested_effective_date DATE NOT NULL,
    requested_by UUID NOT NULL,
    requested_at TIMESTAMP WITHOUT TIME ZONE NOT NULL,
    status VARCHAR(20) NOT NULL,
    decided_by UUID NULL,
    decision_timestamp TIMESTAMP WITHOUT TIME ZONE NULL,
    decision_remarks TEXT NULL,
    created_at TIMESTAMP WITHOUT TIME ZONE NULL,
    updated_at TIMESTAMP WITHOUT TIME ZONE NULL,
    CONSTRAINT pk_engineer_site_transfer_requests PRIMARY KEY (transfer_request_id),
    CONSTRAINT fk_transfer_requests_company
        FOREIGN KEY (company_id) REFERENCES companies(company_id) ON DELETE RESTRICT,
    CONSTRAINT fk_transfer_requests_company_engineer
        FOREIGN KEY (company_id, engineer_id)
        REFERENCES engineers(company_id, engineer_id) ON DELETE RESTRICT,
    CONSTRAINT fk_transfer_requests_company_source_site
        FOREIGN KEY (company_id, source_site_id)
        REFERENCES company_sites(company_id, site_id) ON DELETE RESTRICT,
    CONSTRAINT fk_transfer_requests_company_destination_site
        FOREIGN KEY (company_id, destination_site_id)
        REFERENCES company_sites(company_id, site_id) ON DELETE RESTRICT,
    CONSTRAINT fk_transfer_requests_requested_by
        FOREIGN KEY (requested_by) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT fk_transfer_requests_decided_by
        FOREIGN KEY (decided_by) REFERENCES users(user_id) ON DELETE RESTRICT,
    CONSTRAINT ck_transfer_requests_distinct_sites
        CHECK (source_site_id <> destination_site_id),
    CONSTRAINT ck_transfer_requests_status
        CHECK (status IN ('PENDING', 'APPROVED', 'REJECTED', 'CANCELLED'))
);

CREATE INDEX ix_transfer_requests_engineer_id
    ON engineer_site_transfer_requests (engineer_id);
CREATE INDEX ix_transfer_requests_company_id
    ON engineer_site_transfer_requests (company_id);
CREATE INDEX ix_transfer_requests_status
    ON engineer_site_transfer_requests (status);
CREATE INDEX ix_transfer_requests_requested_at
    ON engineer_site_transfer_requests (requested_at);
CREATE UNIQUE INDEX uq_transfer_requests_pending_engineer
    ON engineer_site_transfer_requests (engineer_id)
    WHERE status = 'PENDING';

COMMIT;
