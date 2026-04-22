{
    'name': 'My Orders',
    'version': '18.0.1.0.0',
    'author': 'Mohammed',
    'category': 'Sales',
    'summary': 'Custom orders management module',
    'depends': ['base', 'sale', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/order_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}
