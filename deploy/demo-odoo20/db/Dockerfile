# PostgreSQL 16 with the pgvector extension (needed by Odoo's AI modules for document search)
FROM postgres:16
RUN apt-get update \
 && apt-get install -y --no-install-recommends postgresql-16-pgvector \
 && rm -rf /var/lib/apt/lists/*
