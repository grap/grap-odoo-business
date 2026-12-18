# Copyright (C) 2014 - Today: GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ResCompany(models.Model):
    _name = "res.company"
    _inherit = ["res.company", "eshop.with.image.mixin"]

    # Inherit Section
    _eshop_invalidation_type = "single"

    _eshop_fields = [
        "eshop_home_text",
        "name",
        "report_legal_description",
        "street",
        "zip",
        "city",
        "email",
        "company_registry",
        "vat",
        "invoice_terms",
        "has_eshop",
        "eshop_minimum_price",
        "eshop_title",
        "website",
        "eshop_list_view_enabled",
        "eshop_catalog_view_enabled",
        "eshop_pay_on_site",
        "eshop_pay_on_site_text",
        "eshop_wallet_enabled",
        "eshop_wallet_recharge_bank",
        "eshop_mollie_enabled",
        "social_facebook",
        "social_linkedin",
        "social_instagram",
        "eshop_image_128",
        "eshop_vat_included",
        "eshop_register_allowed",
        "eshop_register_phone_required",
        "eshop_manage_recovery_moment",
        "eshop_hosting",
        "eshop_registered_capital",
        "eshop_consumer_mediation",
        "eshop_admin_partner_id",
    ]

    _eshop_image_fields = ["eshop_image_128"]

    # Columns Section
    has_eshop = fields.Boolean(string="Has eShop")

    eshop_pricelist_id = fields.Many2one(
        comodel_name="product.pricelist", string="Pricelist Used"
    )

    eshop_minimum_price = fields.Float(string="Minimum Price by eShop")

    eshop_manage_recovery_moment = fields.Boolean(string="Manage recovery Moment")

    eshop_title = fields.Char(string="eShop Title")

    eshop_home_text = fields.Html(string="Text for the eShop Home Page")

    eshop_image_128 = fields.Binary(string="Small Image 128 for the eShop Menu")

    eshop_vat_included = fields.Boolean(string="VAT Included")

    eshop_register_allowed = fields.Boolean(
        string="Allow Register", help="Allow new customer to register on eShop"
    )

    eshop_register_phone_required = fields.Boolean(
        string="Phone number is required",
        default=False,
    )

    eshop_list_view_enabled = fields.Boolean(
        string="Enable List View",
        default=True,
        help="Provide a List view to realize quick purchase.",
    )

    eshop_catalog_view_enabled = fields.Boolean(
        string="Enable Tree View",
        default=True,
        help="Provide a Tree view to navigate into the catalog.",
    )

    # PAYMENT METHODS
    eshop_wallet_enabled = fields.Boolean(
        string="Enable Account Customer Wallet",
        help="Permits your customer to pay with their wallet.",
    )

    eshop_wallet_recharge_bank = fields.Boolean(
        string="Enable recharging Wallet account with bank transfer"
    )

    eshop_mollie_enabled = fields.Boolean(
        string="Enable online payment with Mollie.com"
    )

    eshop_pay_on_site = fields.Boolean(
        string="Enable payment on site",
        default=True,
        help="Permits your customer to pay on site with cash/check etc.",
    )

    eshop_pay_on_site_text = fields.Html(
        string="Payment methods on site",
        help="Write your accepted payment methods : cash/check etc.",
        default="<p></p>",
    )

    # fields related to ir.config_parameter
    eshop_url = fields.Char(string="eShop URL", compute="_compute_eshop_url")

    eshop_invalidation_key = fields.Char(
        string="Invalidation Key",
        compute="_compute_eshop_invalidation_key",
    )

    eshop_admin_partner_id = fields.Many2one(
        comodel_name="res.partner",
        help="This partner will have the possibility"
        " to see the cache content in the eshop",
    )

    # Legal notices field
    eshop_hosting = fields.Html(
        string="Web hosting informations",
    )
    eshop_registered_capital = fields.Float(string="Registered capital")
    eshop_consumer_mediation = fields.Char(string="Consumer Mediator")

    def _get_eshop_config_name(self, param_name):
        self.ensure_one()
        return f"sale_eshop.{param_name}__{self.id}"

    # Compute Section
    def _compute_eshop_url(self):
        IrConfigParameter = self.env["ir.config_parameter"].sudo()
        for company in self:
            company.eshop_url = IrConfigParameter.get_param(
                company._get_eshop_config_name("eshop_url")
            )

    def _compute_eshop_invalidation_key(self):
        IrConfigParameter = self.env["ir.config_parameter"].sudo()
        for company in self:
            company.eshop_invalidation_key = IrConfigParameter.get_param(
                company._get_eshop_config_name("eshop_invalidation_key")
            )

    @api.constrains(
        "has_eshop", "eshop_pay_on_site", "eshop_mollie_enabled", "eshop_wallet_enabled"
    )
    def _check_eshop_payments(self):
        # At least one payment method
        if (
            self.has_eshop
            and not self.eshop_pay_on_site
            and not self.eshop_mollie_enabled
            and not self.eshop_wallet_enabled
        ):
            raise ValidationError(
                _("Eshop : You should choose at least one payment method.")
            )

    # Overwrite section
    @api.model
    def _get_eshop_domain(self):
        return [("id", "=", self.env.company.id)]

    @api.model_create_multi
    def create(self, vals_list):
        companies = super().create(vals_list)
        for company in companies:
            company._create_parameter_if_not_exists()
        return companies

    def write(self, vals):
        res = super().write(vals)
        self._create_parameter_if_not_exists()

        return res

    def _create_parameter_if_not_exists(self):
        IrConfigParameter = self.env["ir.config_parameter"].sudo()
        for company in self.filtered(lambda x: x.has_eshop):
            for config_name in ["eshop_url", "eshop_invalidation_key"]:
                key = company._get_eshop_config_name(config_name)
                param = IrConfigParameter.search([("key", "=", key)])
                if not param:
                    IrConfigParameter.create(
                        {
                            "key": key,
                            "value": "unset",
                        }
                    )
