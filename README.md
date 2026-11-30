# FabricQ

**Open ERP for utilities and public enterprises.**

FabricQ is an open-source ERP distribution. It combines finance, payroll, people, customers, assets, procurement and utility billing in one platform, built on the **unmodified Odoo Community core** (LGPL-3) and Odoo Community Association (OCA) modules.

- No per-user licence fees
- All source code public
- On-premise or any cloud
- Latvian and English user interface

Website: https://fabricq.weget.cc

## Architecture

| Layer | Contents |
| --- | --- |
| FabricQ editions | Utilities · Payroll LV · Public · Integrate |
| OCA community modules | Reviewed, open modules maintained by the Odoo Community Association |
| Odoo Community core | Unmodified [OCA/OCB](https://github.com/OCA/OCB) (Odoo Community Backports), PostgreSQL, Python |

FabricQ **does not modify the core**. Everything FabricQ adds is a separate module, so the platform underneath stays the standard Odoo Community core and upgrades stay clean.

## Editions

| Edition | Status | Scope |
| --- | --- | --- |
| FabricQ Core | Available | Finance and accounting, management accounting, procurement and inventory, CRM and service desk, HR, maintenance and fleet, projects, workflows and documents, reporting |
| FabricQ Utilities | In development | Service contracts and connections, meters and readings, tariffs and mass billing, debt management, consumption forecasting, faults and outages, network operations planning, linear asset lifecycle, safety and LOTO |
| FabricQ Payroll LV | In development | Latvian payroll, personal income tax and social contributions, VID EDS reports, VAT return and VAT payer register checks, schedules, payslips |
| FabricQ Public | In development | Procurement plan with CPV codes, threshold control, contract register, investment plan, approval chains |
| FabricQ Integrate | In development | Connectors to state systems (VID EDS, e-address, registers), GIS and SCADA, Active Directory / Entra ID, document archive, data warehouse feed, open APIs |

See [docs/modules.md](docs/modules.md) for module descriptions.

## Rules as code

Tariffs, tax rates, approval routes and limits are stored as versioned rule packages with their own tests, not hard-coded. A new tariff or tax rate is a configuration release.

## Repositories

| Repository | Purpose |
| --- | --- |
| `FabricQ-ERP/fabricq` | This distribution: documentation, build and deployment |
| `FabricQ-ERP/OCB` | Fork of OCA/OCB, tracked unmodified |
| `FabricQ-ERP/fabricq-utilities`, `fabricq-payroll-lv`, `fabricq-public`, `fabricq-integrate` | Edition modules |

## Licence

FabricQ modules: LGPL-3.0. Odoo Community core: LGPL-3.0.

Odoo is a trademark of Odoo S.A. FabricQ is an independent distribution and is not affiliated with, sponsored or endorsed by Odoo S.A.
