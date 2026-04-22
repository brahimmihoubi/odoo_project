from odoo import models, fields

class MySupplier(models.Model):
    _name = 'my.supplier'
    _description = 'My Supplier'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Supplier Name', required=True, tracking=True)
    email = fields.Char(string='Email')
    phone = fields.Char(string='Phone')
    address = fields.Text(string='Address')
    product_category = fields.Selection([
        ('electronics', 'Electronics'),
        ('furniture', 'Furniture'),
        ('food', 'Food'),
        ('other', 'Other'),
    ], string='Product Category', default='other')
    lead_time = fields.Integer(string='Lead Time (days)', default=7)
    rating = fields.Selection([
        ('1', '⭐'),
        ('2', '⭐⭐'),
        ('3', '⭐⭐⭐'),
        ('4', '⭐⭐⭐⭐'),
        ('5', '⭐⭐⭐⭐⭐'),
    ], string='Rating', default='3')
    active = fields.Boolean(default=True)
    contract_start = fields.Date(string='Contract Start', default=fields.Date.today)
