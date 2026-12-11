{
    'name': 'Lab Equipment',
    'version': '19.0.1.0.0',
    'summary': 'Manage IT lab equipment catalog',
    'category': 'Services',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/category_data.xml',
        'views/lab_equipment_views.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
}