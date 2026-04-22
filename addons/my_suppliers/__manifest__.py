{
    'name': 'My Suppliers',
    'version': '18.0.1.0.0',
    'author': 'Mohammed',
    'category': 'Purchase',
    'summary': 'Custom supplier management module',
    'depends': ['base', 'purchase'],
    'data': [
        'security/ir.model.access.csv',
        'views/supplier_views.xml',
    ],
    'installable': True,
    'auto_install': False,
}
