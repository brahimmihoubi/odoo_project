from odoo import models, fields, api

class ProductCustom(models.Model):
    _name = 'my.product'
    _description = 'Custom Product'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Product Name', required=True, tracking=True)
    description = fields.Text(string='Description')
    price = fields.Float(string='Price', required=True)
    quantity = fields.Integer(string='Quantity in Stock', default=0)
    category = fields.Selection([
        ('electronics', 'Electronics'),
        ('furniture', 'Furniture'),
        ('food', 'Food'),
        ('other', 'Other'),
    ], string='Category', default='other')
    active = fields.Boolean(default=True)
    date_added = fields.Date(string='Date Added', default=fields.Date.today)
