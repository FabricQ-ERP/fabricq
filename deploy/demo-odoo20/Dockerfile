# FabricQ demo image: Odoo 20.0 Enterprise.
# Base: official Odoo 20.0 image (Community, all system dependencies and entrypoint).
# The Odoo Enterprise .deb replaces the Community package of the same build line.
# "+e" sorts below the Community version string in Debian ordering, hence --allow-downgrades.
# The .deb is licensed (OEEL-1): it is provided at build time from the server and is
# never committed to git or pushed to a public image registry.
FROM odoo:20.0

USER root
ARG ODOO_DEB=odoo_20.0+e.20261214_all.deb
COPY ${ODOO_DEB} /tmp/odoo.deb
RUN apt-get update \
 && apt-get install -y --no-install-recommends --allow-downgrades /tmp/odoo.deb \
 && rm -f /tmp/odoo.deb \
 && rm -rf /var/lib/apt/lists/*
USER odoo
