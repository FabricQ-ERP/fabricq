# FabricQ demo on Odoo 20 Enterprise: company, users, subscription registration.
# Run with `odoo shell`; secrets come from environment variables, never from git.
import os

ICP = env['ir.config_parameter'].sudo()

# Company
company = env.company
vals = {'name': 'Demo Ūdenssaimniecība SIA', 'country_id': env.ref('base.lv').id}
if company.currency_id != env.ref('base.EUR'):
    vals['currency_id'] = env.ref('base.EUR').id
company.write(vals)

# Admin password
admin = env.ref('base.user_admin')
admin.write({'password': os.environ['ADMIN_PW'], 'lang': 'lv_LV', 'tz': 'Europe/Riga'})

# Demo user (internal user; groups widened by the demo data scripts)
Users = env['res.users'].with_context(no_reset_password=True)
demo = Users.search([('login', '=', 'demo')], limit=1)
if not demo:
    demo = Users.create({'name': 'Demo Lietotājs', 'login': 'demo', 'lang': 'lv_LV', 'tz': 'Europe/Riga',
                         'group_ids': [(4, env.ref('base.group_user').id)]})
demo.password = os.environ['DEMO_PW']
fq_user = env.ref('fabricq_utility_base.group_fabricq_utility_user', raise_if_not_found=False)
if fq_user:
    demo.write({'group_ids': [(4, fq_user.id)]})

# Login page: no database manager, no public signup or reset
ICP.set_str('auth_signup.invitation_scope', 'b2b')
ICP.set_str('auth_signup.reset_password', 'False')

# Odoo Enterprise subscription registration
ICP.set_str('database.enterprise_code', os.environ['ENTERPRISE_CODE'])
env.cr.commit()
try:
    env['publisher_warranty.contract'].update_notification(cron_mode=False)
except Exception as e:
    print('REGISTRATION_ERROR', repr(e)[:300])
env.cr.commit()
for key in ('database.expiration_date', 'database.expiration_reason', 'database.enterprise_code'):
    val = ICP.get_str(key)
    if key == 'database.enterprise_code' and val:
        val = val[:3] + '…'
    print('PARAM', key, val)
print('SETUP_OK')
