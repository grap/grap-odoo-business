# Copyright (C) 2013 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
{
    "name": "Account - Move Change Number",
    "version": "16.0.2.0.0",
    "category": "Accounting",
    "summary": "Allow special user to rename account move",
    "author": "GRAP",
    "website": "https://github.com/grap/grap-odoo-business",
    "license": "AGPL-3",
    "depends": [
        # OCA
        "account_move_name_sequence",
        "confirmation_wizard",
    ],
    "data": [
        "security/res_groups.xml",
        "views/view_account_move.xml",
    ],
    "demo": [
        "demo/res_groups.xml",
        "demo/account_journal.xml",
        "demo/account_account.xml",
        "demo/account_move.xml",
    ],
    "installable": True,
}
