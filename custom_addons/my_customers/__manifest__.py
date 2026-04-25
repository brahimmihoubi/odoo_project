{
    'name': 'My Customers',
    'version': '18.0.1.0.0',
    'author': 'Mohammed',
    'category': 'Sales',
    'summary': 'Custom customer management module',
    'depends': ['base', 'sale'],
    'data': [
        'security/ir.model.access.csv',
        'views/customer_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}
