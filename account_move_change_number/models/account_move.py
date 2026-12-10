# Copyright (C) 2013 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).


from odoo import _, models
from odoo.exceptions import UserError


class AccountMove(models.Model):
    _inherit = "account.move"

    def action_rename_account_move_change_number(self):
        moves = self.browse(self.env.context.get("active_ids", []))
        action = self.env["confirmation.wizard"].confirm_message(
            _(
                "Are you sure you want to rename the %(move_qty)s moves ?",
                move_qty=len(moves),
            ),
            records=moves,
            title="Confirm",
            method="_rename_account_move_change_number",
        )
        return action

    def _rename_account_move_change_number(self):
        if not (
            self.env.is_admin()
            or self.env.user.has_group(
                "account_move_change_number.group_account_move_change_number"
            )
        ):
            raise UserError(
                _(
                    "You can not rename account moves because you're not "
                    "a member of the group 'Rename Account Moves'"
                )
            )
        for move in self:
            move.button_cancel()
            # need to reset name to trigger new name
            move.name = "/"
            move.action_post()

        return True
