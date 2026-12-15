# FabricQ demo: role-based demo users, Latvian app names, app order, technical apps hidden.
# Run in odoo shell with DEMO_PW in the environment. Re-run after module upgrades (menus are reset on update).
import os
pw = os.environ['DEMO_PW']
ref = lambda x: env.ref(x, raise_if_not_found=False)
missing = []
def groups(xids):
    out = []
    for x in xids:
        g = ref(x)
        (out.append(g.id) if g else missing.append(x))
    return out

# 1) Latvian names and order of top-level apps
apps = [
    ('mail.menu_root_discuss', 'Saziņa', 5),
    ('calendar.mail_menu_calendar', 'Kalendārs', 6),
    ('project_todo.menu_todo_todos', 'Uzdevumi', 7),
    ('spreadsheet_dashboard.spreadsheet_dashboard_menu_root', 'Pārskati', 8),
    ('fabricq_utility_base.menu_fabricq_utility_root', 'Patērētāji', 9),
    ('helpdesk.menu_helpdesk_root', 'Klientu pieteikumi', 21),
    ('maintenance.menu_maintenance_title', 'Apkope', 22),
    ('planning.planning_menu_root', 'Plānošana', 23),
    ('project.menu_main_pm', 'Projekti', 24),
    ('fleet.menu_root', 'Autoparks', 25),
    ('stock.menu_stock_root', 'Krājumi', 30),
    ('stock_barcode.stock_barcode_menu', 'Svītrkodi', 31),
    ('quality_control.menu_quality_root', 'Kvalitāte', 32),
    ('repair.menu_repair_order', 'Remonti', 33),
    ('purchase.menu_purchase_root', 'Iepirkumi', 34),
    ('approvals.approvals_menu_root', 'Apstiprinājumi', 35),
    ('accountant.menu_accounting', 'Grāmatvedība', 40),
    ('account.menu_finance', 'Rēķini', 41),
    ('hr_expense.menu_hr_expense_root', 'Izdevumi', 42),
    ('hr.menu_hr_root', 'Darbinieki', 50),
    ('hr_holidays.menu_hr_holidays_root', 'Prombūtnes', 51),
    ('hr_attendance.menu_hr_attendance_root', 'Darba laiks', 52),
    ('hr_timesheet.timesheet_menu_root', 'Laika uzskaite', 53),
    ('hr_payroll.menu_hr_payroll_root', 'Algas', 54),
    ('hr_appraisal.menu_hr_appraisal_root', 'Novērtēšana', 55),
    ('hr_recruitment.menu_hr_recruitment_root', 'Personāla atlase', 56),
    ('mass_mailing.mass_mailing_menu_root', 'E-pasta kampaņas', 60),
    ('mass_mailing_sms.mass_mailing_sms_menu_root', 'SMS kampaņas', 61),
    ('marketing_automation.marketing_automation_menu', 'Kampaņu automatizācija', 62),
    ('voip.menu_voip_root', 'Telefons', 63),
    ('appointment.main_menu_appointments', 'Tikšanās', 64),
    ('documents.menu_root', 'Dokumenti', 70),
    ('sign.menu_document', 'E-paraksts', 71),
    ('knowledge.knowledge_menu_root', 'Zināšanu bāze', 72),
    ('contacts.menu_contacts', 'Kontakti', 73),
    ('website.menu_website_configuration', 'Mājaslapa', 80),
    ('data_recycle.menu_data_cleaning_root', 'Datu tīrīšana', 900),
]
for xid, name, seq in apps:
    m = ref(xid)
    if not m:
        missing.append(xid); continue
    m.with_context(lang='lv_LV').write({'name': name, 'sequence': seq})

# 1b) one set of line icons (Lucide, ISC) from fabricq_backend_theme
ICONS = {'mail.menu_root_discuss': 'messages-square', 'calendar.mail_menu_calendar': 'calendar', 'project_todo.menu_todo_todos': 'list-checks', 'spreadsheet_dashboard.spreadsheet_dashboard_menu_root': 'layout-dashboard', 'fabricq_utility_base.menu_fabricq_utility_root': 'gauge', 'helpdesk.menu_helpdesk_root': 'headset', 'maintenance.menu_maintenance_title': 'wrench', 'planning.planning_menu_root': 'calendar-range', 'project.menu_main_pm': 'folder-kanban', 'fleet.menu_root': 'truck', 'stock.menu_stock_root': 'package', 'stock_barcode.stock_barcode_menu': 'scan-barcode', 'quality_control.menu_quality_root': 'badge-check', 'repair.menu_repair_order': 'hammer', 'purchase.menu_purchase_root': 'shopping-cart', 'approvals.approvals_menu_root': 'stamp', 'accountant.menu_accounting': 'book-open', 'account.menu_finance': 'receipt', 'hr_expense.menu_hr_expense_root': 'wallet', 'hr.menu_hr_root': 'users', 'hr_holidays.menu_hr_holidays_root': 'calendar-off', 'hr_attendance.menu_hr_attendance_root': 'clock', 'hr_timesheet.timesheet_menu_root': 'timer', 'hr_payroll.menu_hr_payroll_root': 'banknote', 'hr_appraisal.menu_hr_appraisal_root': 'target', 'hr_recruitment.menu_hr_recruitment_root': 'user-plus', 'mass_mailing.mass_mailing_menu_root': 'mail', 'mass_mailing_sms.mass_mailing_sms_menu_root': 'message-square', 'marketing_automation.marketing_automation_menu': 'workflow', 'voip.menu_voip_root': 'phone', 'appointment.main_menu_appointments': 'calendar-clock', 'documents.menu_root': 'files', 'sign.menu_document': 'signature', 'knowledge.knowledge_menu_root': 'library', 'contacts.menu_contacts': 'contact', 'website.menu_website_configuration': 'globe', 'data_recycle.menu_data_cleaning_root': 'eraser', 'base.menu_management': 'blocks', 'base.menu_administration': 'settings', 'base.menu_tests': 'flask-conical', 'mrp.menu_mrp_root': 'factory', 'mrp_workorder.menu_mrp_workorder_root': 'hard-hat', 'iot.iot_menu_root': 'cpu', 'crm.crm_menu_root': 'handshake', 'sale.sale_menu_root': 'tag', 'sale_subscription.menu_sale_subscription_root': 'repeat', 'sale_renting.rental_menu_root': 'key', 'utm.menu_link_tracker_root': 'link'}
for xid, icon in ICONS.items():
    m = ref(xid)
    if m:
        m.web_icon = 'fabricq_backend_theme,static/src/img/apps/%s.svg' % icon
    else:
        missing.append(xid)

# 1c) FabricQ industry apps: own icon shade (pale cobalt), shown as one block after the personal apps
m = ref('fabricq_utility_base.menu_fabricq_utility_root')
if m:
    m.web_icon = 'fabricq_suite,static/src/img/gauge.svg'

# 2) technical / unused apps: administrators only
sysg = ref('base.group_system')
for xid in ('base.menu_management', 'base.menu_tests', 'data_recycle.menu_data_cleaning_root', 'iot.iot_menu_root',
            'mrp.menu_mrp_root', 'mrp_workorder.menu_mrp_workorder_root', 'utm.menu_link_tracker_root',
            'sale_renting.rental_menu_root', 'sale_subscription.menu_sale_subscription_root', 'crm.crm_menu_root', 'sale.sale_menu_root'):
    m = ref(xid)
    if m:
        m.group_ids = [(6, 0, [sysg.id])]
    else:
        missing.append(xid)

# 2b) apps shown only to the roles that work in them (self-service apps stay for everyone)
restrict = {
    'website.menu_website_configuration': ['website.group_website_designer'],
    'appointment.main_menu_appointments': ['appointment.group_appointment_manager', 'appointment.group_appointment_user'],
    'contacts.menu_contacts': ['base.group_partner_manager'],
    'planning.planning_menu_root': ['planning.group_planning_user'],
    'maintenance.menu_maintenance_title': ['maintenance.group_equipment_manager'],
    'hr_appraisal.menu_hr_appraisal_root': ['hr_appraisal.group_hr_appraisal_user'],
    'hr.menu_hr_root': ['hr.group_hr_user'],
    'fabricq_suite.menu_billing': ['account.group_account_invoice', 'fabricq_utility_base.group_fabricq_utility_user'],
    'fabricq_suite.menu_payplans': ['account.group_account_invoice'],
    'fabricq_suite.menu_network': ['maintenance.group_equipment_manager'],
    'fabricq_suite.menu_contracts': ['account.group_account_invoice', 'purchase.group_purchase_user'],
    'fabricq_suite.menu_procplan': ['purchase.group_purchase_user'],
    'fabricq_suite.menu_invest': ['account.group_account_readonly'],
}
for xid, gx in restrict.items():
    m = ref(xid)
    if m:
        m.group_ids = [(6, 0, groups(gx))]
    else:
        missing.append(xid)

# 3) role-based demo users (all with the same demo password)
base = ['base.group_user']
roles = [
    ('vaditajs', 'Vadītājs (demo)', base + ['account.group_account_readonly', 'project.group_project_user', 'helpdesk.group_helpdesk_user',
        'maintenance.group_equipment_manager', 'purchase.group_purchase_user', 'stock.group_stock_user', 'hr.group_hr_user',
        'fleet.fleet_group_user', 'fabricq_utility_base.group_fabricq_utility_user', 'approvals.group_approval_manager',
        'documents.group_documents_user', 'planning.group_planning_user', 'base.group_partner_manager',
        # manager sees every business area (read/approve), incl. payroll, timesheets, appraisals, recruitment, campaigns, phone, e-sign, appointments
        'hr_payroll.group_hr_payroll_user', 'hr_timesheet.group_hr_timesheet_approver', 'hr_appraisal.group_hr_appraisal_user',
        'hr_recruitment.group_hr_recruitment_user', 'hr_attendance.group_hr_attendance_officer', 'mass_mailing.group_mass_mailing_user',
        'voip.group_voip_officer', 'appointment.group_appointment_user', 'account.group_account_invoice', 'quality.group_quality_user']),
    ('gramatvede', 'Grāmatvede (demo)', base + ['account.group_account_manager', 'purchase.group_purchase_user',
        'hr_expense.group_hr_expense_manager', 'documents.group_documents_user', 'approvals.group_approval_user']),
    ('apkope', 'Apkopes inženieris (demo)', base + ['maintenance.group_equipment_manager', 'stock.group_stock_user', 'fleet.fleet_group_user',
        'fabricq_utility_base.group_fabricq_utility_user', 'project.group_project_user', 'planning.group_planning_user',
        'quality.group_quality_user', 'stock_barcode.group_barcode_user']),
    ('klienti', 'Klientu apkalpošana (demo)', base + ['helpdesk.group_helpdesk_user', 'fabricq_utility_base.group_fabricq_utility_user',
        'account.group_account_invoice', 'mass_mailing.group_mass_mailing_user', 'voip.group_voip_officer', 'base.group_partner_manager', 'appointment.group_appointment_user']),
    ('iepirkumi', 'Iepirkumu speciālists (demo)', base + ['purchase.group_purchase_manager', 'stock.group_stock_user',
        'approvals.group_approval_user', 'documents.group_documents_user']),
    ('personals', 'Personāla speciāliste (demo)', base + ['hr.group_hr_manager', 'hr_holidays.group_hr_holidays_manager',
        'hr_payroll.group_hr_payroll_user', 'hr_appraisal.group_hr_appraisal_manager', 'hr_recruitment.group_hr_recruitment_user',
        'hr_attendance.group_hr_attendance_officer', 'hr_timesheet.group_hr_timesheet_approver']),
]
Users = env['res.users'].with_context(no_reset_password=True)
company = env.company
for login, name, gx in roles:
    vals = {'name': name, 'group_ids': [(6, 0, groups(gx))], 'lang': 'lv_LV', 'company_id': company.id, 'company_ids': [(6, 0, [company.id])]}
    u = Users.search([('login', '=', login)], limit=1)
    if u:
        u.write(vals)
    else:
        vals['login'] = login
        u = Users.create(vals)
    u.password = pw
    if not u.employee_ids and 'hr.employee' in env:
        env['hr.employee'].create({'name': name.replace(' (demo)', ''), 'user_id': u.id, 'company_id': company.id})

# 4) the old demo user becomes the manager role (no administrator rights)
demo = Users.search([('login', '=', 'demo')], limit=1)
mgr = Users.search([('login', '=', 'vaditajs')], limit=1)
if demo and mgr:
    demo.write({'group_ids': [(6, 0, mgr.group_ids.ids)]})
    # the demo user edits the public website in the Website editor (needs designer rights)
    demo.write({'group_ids': [(4, env.ref('website.group_website_designer').id)]})

# 5) AI agents (fabricq_mcp): demo + admin manage agents; one customer-service agent with its own user.
#    The agent user has no password (it works only through an MCP key issued in the agent form).
if 'fabricq.mcp.agent' in env:
    mcp_mgr = env.ref('fabricq_mcp.group_fabricq_mcp_manager')
    (demo | env.ref('base.user_admin')).write({'group_ids': [(4, mcp_mgr.id)]})
    klienti = Users.search([('login', '=', 'klienti')], limit=1)
    agent_user = Users.with_context(active_test=False).search([('login', '=', 'agent.klienti')], limit=1)
    agent_vals = {'name': 'MI aģents: klientu serviss', 'lang': 'lv_LV', 'company_id': company.id,
                  'company_ids': [(6, 0, [company.id])], 'group_ids': [(6, 0, klienti.group_ids.ids)]}
    if agent_user:
        agent_user.write(agent_vals)
    else:
        agent_user = Users.create(dict(agent_vals, login='agent.klienti'))
    scope = env['ir.model'].search([('model', 'in', [
        'helpdesk.ticket', 'res.partner', 'fabricq.contract', 'fabricq.payment.plan',
        'fabricq.payment.plan.line', 'account.move'])])
    hidden = env['ir.model.fields'].search([('model', '=', 'res.partner'), ('name', 'in', ['vat', 'bank_ids'])])
    Agent = env['fabricq.mcp.agent'].with_context(active_test=False)
    agent = Agent.search([('user_id', '=', agent_user.id)], limit=1)
    agent_profile = {
        'name': 'Klientu servisa aģents', 'user_id': agent_user.id, 'active': True, 'readonly': False,
        'direct_fault': True, 'model_scope': 'list', 'model_ids': [(6, 0, scope.ids)],
        'hidden_field_ids': [(6, 0, hidden.ids)],
        'note': 'Demo aģents: atbild uz klientu jautājumiem, reģistrē bojājumus un sagatavo maksājumu plānu priekšlikumus.',
    }
    if agent:
        agent.write(agent_profile)
    else:
        Agent.create(agent_profile)
    print('MCP agent', agent_user.login, len(scope), 'models')

env.cr.commit()
print('MISSING', sorted(set(missing)))
for login, name, gx in roles + [('demo', 'demo', [])]:
    u = Users.search([('login', '=', login)])
    vis = env['ir.ui.menu'].with_user(u).with_context(lang='lv_LV')._visible_menu_ids()
    tops = env['ir.ui.menu'].with_context(lang='lv_LV').search([('parent_id', '=', False), ('id', 'in', list(vis))], order='sequence')
    print('ROLE', login, u.has_group('base.group_system'), len(tops), ' / '.join(tops.mapped('name')))
