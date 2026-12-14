# Demo water utility website: name, logo, contacts and top menu (run in odoo shell)
from odoo.tools.binary import BinaryBytes
from odoo.tools.misc import file_path
W = env['website'].browse(1)
logo = open(file_path('website_demo_water_utility/static/src/img/logo.png'), 'rb').read()
W.write({'name': 'Demo Ūdenssaimniecība', 'logo': BinaryBytes(logo, 'logo.png')})
W.company_id.write({'phone': '+371 6000 0001', 'email': 'klienti@udens.demo', 'website': 'https://app.fabricq.weget.cc'})
Menu = env['website.menu']
top = W.menu_id
for m in top.child_id:
    if m.url not in ('/', '/contactus'):
        m.unlink()
for m in top.child_id:
    if m.url in ('/', '/contactus'):
        m.unlink()
items = [('Plānotie darbi', '/#darbi', 20), ('Ūdens kvalitāte', '/#kvalitate', 30),
         ('Ziņot par bojājumu', '/helpdesk', 40), ('Klienta portāls', '/my', 50)]
for name, url, seq in items:
    m = top.child_id.filtered(lambda x: x.url == url)
    if m:
        m.write({'name': name, 'sequence': seq})
    else:
        Menu.create({'name': name, 'url': url, 'sequence': seq, 'parent_id': top.id, 'website_id': W.id})
team = env['helpdesk.team'].search([], limit=1)
if team:
    team.name = 'Bojājumi un pieteikumi'
# placeholder contacts in standard website templates -> demo contacts (website-specific copies)
for key in ('website.header_text_element', 'website.contactus'):
    v = env['ir.ui.view'].with_context(website_id=W.id).search([('key', '=', key)], limit=1)
    arch = v.arch.replace('+1 555-555-5556', '+371 6000 0001').replace('info@yourcompany.example.com', 'klienti@udens.demo')
    if arch != v.arch:
        v.with_context(website_id=W.id).write({'arch': arch})
env.cr.commit()
print('WEBSITE_OK', W.name, [(m.name, m.url) for m in top.child_id.sorted('sequence')])
