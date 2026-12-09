# FabricQ

**The open ERP built for AI.** Open-source ERP · Open-core · LGPL-3.

FabricQ is an open-source ERP distribution. It combines finance, payroll, people, customers, assets, procurement and utility billing in one platform, built on the **unmodified Odoo Community core** (LGPL-3) and Odoo Community Association (OCA) modules.

- No per-user licence fees
- All source code public
- On-premise or any cloud
- Latvian and English user interface

Website: https://fabricq.weget.cc

## Architecture

| Layer | Contents |
| --- | --- |
| FabricQ editions | Utilities · Payroll LV · Public · Integrate · Education |
| OCA community modules | Reviewed, open modules maintained by the Odoo Community Association |
| Odoo Community core | Odoo Community **19.0**, unmodified ([odoo/odoo](https://github.com/odoo/odoo), mirrored at [FabricQ-ERP/odoo](https://github.com/FabricQ-ERP/odoo)), PostgreSQL, Python |

FabricQ **does not modify the core**. Everything FabricQ adds is a separate module, so the platform underneath stays the standard Odoo Community core and upgrades stay clean.

**Pinned version: Odoo 19.0.** 19.0 is the newest version with broad OCA module coverage; FabricQ moves to 20.0 when the OCA modules it depends on are migrated.

## Editions

| Edition | Status | Scope |
| --- | --- | --- |
| FabricQ Core | Available | Finance and accounting, management accounting, procurement and inventory, CRM and service desk, HR, maintenance and fleet, projects, workflows and documents, reporting |
| FabricQ Utilities | In development (base and Meters & readings working, tested on Odoo 19) | Service contracts and connections, meters and readings, tariffs and mass billing, debt management, consumption forecasting, faults and outages, network operations planning, linear asset lifecycle, safety and LOTO |
| FabricQ Payroll LV | In development | Latvian payroll, personal income tax and social contributions, VID EDS reports, VAT return and VAT payer register checks, schedules, payslips |
| FabricQ Public | In development | Procurement plan with CPV codes, threshold control, contract register, investment plan, approval chains |
| FabricQ Integrate | In development | Connectors to state systems (VID EDS, e-address, registers), GIS and SCADA, Active Directory / Entra ID, document archive, data warehouse feed, open APIs |
| FabricQ Education | In development (base module working, tested on Odoo 19) | Study administration for colleges and universities, built on the OpenEduCat Community modules; vendor usage reporting switched off |

See [docs/modules.md](docs/modules.md) for module descriptions.

## ERP as Code

Every business rule is versioned, tested and auditable, so people and AI can change it safely.

| Kind of rule | Example | How FabricQ keeps it |
| --- | --- | --- |
| Parameters | Water tariff per m³, VAT rate, contribution rate | Dated records with a "valid from" date |
| Tables | Tax brackets, penalty steps, approval limits | Dated decision tables |
| Logic | How allowances combine, sick-pay calculation, contribution caps | Formulas in versioned rule sets, one version per legal period |

Rules ship as data in the module repositories, each version with automated tests. FabricQ uses the salary-rule pattern of the Odoo Community payroll modules; there is no separate rules engine.

## Repositories

| Repository | Purpose |
| --- | --- |
| `FabricQ-ERP/fabricq` | This distribution: documentation, build and deployment |
| `FabricQ-ERP/odoo` | Fork of odoo/odoo, tracked unmodified; FabricQ pins branch 19.0 |
| `FabricQ-ERP/fabricq-utilities`, `fabricq-payroll-lv`, `fabricq-public`, `fabricq-integrate`, `fabricq-education` | Edition modules |
| `FabricQ-ERP/openeducat_erp` | Fork of [openeducat/openeducat_erp](https://github.com/openeducat/openeducat_erp) (LGPL-3), tracked unmodified on branch 19.0; upstream education modules that FabricQ Education builds on |

## Licence

FabricQ modules: LGPL-3.0. Odoo Community core: LGPL-3.0.

Odoo is a trademark of Odoo S.A. FabricQ is an independent distribution and is not affiliated with, sponsored or endorsed by Odoo S.A.

OpenEduCat is a product of OpenEduCat Inc. FabricQ is not affiliated with, sponsored or endorsed by OpenEduCat Inc.
