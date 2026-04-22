from odoo import models, fields

class MyCustomer(models.Model):
    _name = 'my.customer'
    _description = 'My Customer'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Customer Name', required=True, tracking=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Text(string='Address')
    customer_type = fields.Selection([
        ('individual', 'Individual'),
        ('company', 'Company'),
    ], string='Type', default='individual')
    loyalty_points = fields.Integer(string='Loyalty Points', default=0)
    active = fields.Boolean(default=True)
    registration_date = fields.Date(string='Registration Date', default=fields.Date.today)
