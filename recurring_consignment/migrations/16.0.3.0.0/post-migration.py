# Copyright (C) 2026 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.logging()
def _fill_consignment_invoice_line_id(env):
    _logger.info("Populate consignment_invoice_line_id from consignment_invoice_id ...")
    env.cr.execute("SELECT distinct(consignment_invoice_id) from account_move_line;")
    old_invoice_ids = [x[0] for x in env.cr.fetchall()]
    for old_invoice_id in old_invoice_ids:
        invoice_commission = env["account.move"].search()
        import pdb

        pdb.set_trace()


@openupgrade.migrate()
def migrate(env, version):
    if openupgrade.column_exists(env.cr, "account_move_line", "consignment_invoice_id"):
        # We come from V12
        pass
        # _fill_consignment_invoice_line_id(env)
