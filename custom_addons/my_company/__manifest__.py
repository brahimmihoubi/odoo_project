{
    'name': 'My Company Module',
    'version': '18.0.1.0.0',
    'author': 'Mohammed',
    'category': 'My Company Module',
    'summary': 'Custom module for company management',
    'depends': ['base', 'sale', 'stock'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_custom_views.xml',
        'report/product_report.xml',
    ],
    'installable': True,
    'auto_install': False,
}
