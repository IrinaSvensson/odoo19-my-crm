# /usr/share/odoo-irina/my_crm/__manifest__.py
{
    'name': 'My CRM',
    'version': '1.0',
    'summary': "Enkel mini-CRM: leads och kontakter",
    'category': 'Sales/CRM',
    'description': "En liten CRM-modul för att hantera leads och grundläggande kontaktinfo.",
    'author': 'Irina',
    'license': 'AGPL-3',
    'depends': ["base", "contacts"],
    'data': [

       "security/ir.model.access.csv",
        "views/views.xml",
    ],
    'application': True,
    'installable': True,

}
