# -*- coding: utf-8 -*-
import utils.transport
import utils.session
{
    'name': 'Partner Industry Base',
    'version': '16.0.1.0.0',
    'summary': 'Base module for Industry and Tone fields',
    'author': 'Codenomad',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'views/res_partner_view.xml',
    ],
    'installable': True,
    'application': False,
}
