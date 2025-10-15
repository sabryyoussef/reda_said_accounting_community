# -*- coding: utf-8 -*-
{
    'name': 'Account Reports Compatibility Layer',
    'version': '16.0.1.0.0',
    'category': 'Accounting',
    'summary': 'Compatibility layer for account_reports enterprise module',
    'description': """
        Provides stub models and compatibility for modules that depend on
        account_reports enterprise module, allowing them to work with
        community accounting modules.
    """,
    'author': 'Migration Team',
    'license': 'LGPL-3',
    'depends': [
        'om_account_accountant',
        'accounting_pdf_reports',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/report_data.xml',
        'views/menu_views.xml',
        'views/account_report_views.xml',
        'views/report_templates.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
