from odoo import models, fields

class MyOrder(models.Model):
    _name = 'my.order'
    _description = 'My Sales Order'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Order Reference', required=True, tracking=True)
    customer_name = fields.Char(string='Customer', required=True)
    order_date = fields.Date(string='Order Date', default=fields.Date.today)
    delivery_date = fields.Date(string='Delivery Date')
    total_amount = fields.Float(string='Total Amount')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ], string='Status', default='draft', tracking=True)
    notes = fields.Text(string='Notes')
