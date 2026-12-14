# FabricQ demo on Odoo 20.0 Enterprise

Runs at app.fabricq.weget.cc. Three code sources, one image:

| Part | Source |
| --- | --- |
| Odoo core and Community modules | Odoo 20.0 Enterprise .deb (installed in the image) |
| Odoo Enterprise modules | private repo `FabricQ-ERP/odoo-enterprise`, branch `20.0` (mounted, first on the addons path, so edits there win over the packaged copy) |
| FabricQ modules | `FabricQ-ERP/fabricq-utilities`, branch `20.0` (mounted) |

The licensed .deb and the built image stay on the server; they are never committed or pushed to a public registry.

## Build and run

    cp .env.example .env   # set DB_PASSWORD and the folders
    docker compose build
    docker compose up -d

The database is registered with the Odoo Enterprise subscription code in Settings (the code is not stored in git).
