{
    'name': 'Lab Equipment Request',
    'version': '19.0.1.0.0',
    'summary': 'Approval workflow for equipment purchase requests',
    'category': 'Services',
    'license': 'LGPL-3',
    'depends': ['lab_equipment'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/equipment_request_views.xml',
    ],
    'application': False,
    'installable': True,
}