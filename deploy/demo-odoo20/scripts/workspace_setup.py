# FabricQ demo: "Mana darba vieta" as home screen for role users + a little live demo data. Idempotent-ish (tags demo records).
from datetime import timedelta
from odoo import fields
log = []
def step(name, fn):
    try:
        with env.cr.savepoint():
            fn(); log.append('OK ' + name)
    except Exception as e:
        log.append('FAIL %s: %r' % (name, e)[:300])

U = env['res.users']
logins = ['vaditajs', 'gramatvede', 'apkope', 'klienti', 'iepirkumi', 'personals', 'demo']
users = {l: U.search([('login', '=', l)], limit=1) for l in logins}
act = env.ref('fabricq_workspace.action_workspace')
for u in users.values():
    if u:
        u.action_id = act.id
today = fields.Date.context_today(U)
TAG = '\u200b'  # invisible marker so the script stays idempotent without visible tags

def tickets():
    T = env['helpdesk.ticket']
    if T.search_count([('name', 'like', TAG)]):
        return
    team = env['helpdesk.team'].search([], limit=1)
    P = env['res.partner']
    rows = [('Noplūde pagrabā, Brīvības iela 115', users['klienti']), ('Nav ūdens, Lāčplēša iela 66', False),
            ('Rēķinā nepareizs skaitītāja rādījums', users['klienti']), ('Aizsērējusi kanalizācija, Dzirciema iela 52', False),
            ('Jauna pieslēguma pieprasījums', users['klienti']), ('Zems spiediens 5. stāvā', False)]
    for i, (name, u) in enumerate(rows):
        p = P.search([('name', '=', 'Klients %d' % (i + 1))], limit=1) or P.create({'name': 'Klients %d' % (i + 1)})
        T.create({'name': '%s %s' % (name, TAG), 'team_id': team.id, 'partner_id': p.id, 'user_id': u.id if u else False})

def approvals():
    R = env['approval.request']
    if R.search_count([('name', 'like', TAG)]):
        return
    cat = env['approval.category'].search([('name', '=', 'Iekšējs pieprasījums')], limit=1) or env['approval.category'].create({
        'name': 'Iekšējs pieprasījums', 'approval_minimum': 1,
        'approver_ids': [(0, 0, {'user_id': users['vaditajs'].id, 'required': True}), (0, 0, {'user_id': users['demo'].id})]})
    for name, who in [('Sūkņa rezerves daļas', 'apkope'), ('Darba apģērbs brigādei', 'apkope'), ('Klēpjdators klientu centram', 'klienti')]:
        r = R.with_user(users[who]).create({'name': '%s %s' % (name, TAG), 'category_id': cat.id, 'request_owner_id': users[who].id})
        r.action_confirm()

def activities():
    MA = env['mail.activity']
    if MA.search_count([('summary', 'like', TAG)]):
        return
    todo = env.ref('mail.mail_activity_data_todo')
    targets = {
        'gramatvede': env['account.move'].search([('move_type', '=', 'out_invoice'), ('state', '=', 'posted')], limit=2),
        'klienti': env['helpdesk.ticket'].search([('name', 'like', TAG)], limit=2),
        'apkope': env['maintenance.request'].search([], limit=2),
        'iepirkumi': env['purchase.order'].search([], limit=2),
        'vaditajs': env['purchase.order'].search([], limit=1),
        'personals': env['hr.employee'].search([], limit=2),
    }
    texts = {'gramatvede': 'Pārbaudīt apmaksu', 'klienti': 'Atzvanīt klientam', 'apkope': 'Saskaņot darbu laiku',
             'iepirkumi': 'Pieprasīt piegādes datumu', 'vaditajs': 'Izskatīt pasūtījumu', 'personals': 'Sagatavot līguma grozījumus'}
    for login, recs in targets.items():
        for r in recs:
            r.activity_schedule(activity_type_id=todo.id, summary='%s %s' % (texts[login], TAG),
                                date_deadline=today, user_id=users[login].id)

def bill():
    M = env['account.move']
    if M.search_count([('ref', '=', 'DEMO-BILL-1')]):
        return
    v = env['res.partner'].search([('name', '=', 'SIA Cauruļu Serviss')], limit=1) or env['res.partner'].create({'name': 'SIA Cauruļu Serviss', 'is_company': True})
    M.create({'move_type': 'in_invoice', 'partner_id': v.id, 'ref': 'DEMO-BILL-1', 'invoice_date': today,
              'invoice_line_ids': [(0, 0, {'name': 'Aizbīdņi DN150', 'quantity': 4, 'price_unit': 310})]})

def emergency():
    MR = env['maintenance.request']
    if MR.search_count([('name', 'like', TAG)]):
        return
    MR.create({'name': 'Avārija: maģistrālā vada plīsums, Imanta %s' % TAG, 'maintenance_type': 'corrective', 'priority': '3',
               'schedule_date': fields.Datetime.now()})

def strip_old_tags():
    for model, field in [('helpdesk.ticket', 'name'), ('approval.request', 'name'), ('mail.activity', 'summary'), ('maintenance.request', 'name')]:
        for r in env[model].search([(field, 'like', ' [demo]')]):
            r[field] = r[field].replace(' [demo]', TAG)

for n, f in [('strip', strip_old_tags), ('tickets', tickets), ('approvals', approvals), ('activities', activities), ('bill', bill), ('emergency', emergency)]:
    step(n, f)
env.cr.commit()
print('\n'.join(log))
for l, u in users.items():
    if u:
        d = U.with_user(u).fabricq_workspace_data()
        print('WS', l, ' | '.join('%s: %s' % (s['title'], ', '.join('%s=%s' % (t['label'], t['count']) for t in s['tiles'])) for s in d['sections'])[:700])
        print('QA', l, [q['label'] for q in d['quick']])
