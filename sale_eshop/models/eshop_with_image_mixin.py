# Copyright (C) 2014-Today GRAP (http://www.grap.coop)
# @author: Sylvain LE GAL (https://twitter.com/legalsylvain)
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).


from odoo import api, fields, models


class EshopWithImageMixin(models.AbstractModel):
    _name = "eshop.with.image.mixin"
    _inherit = "eshop.mixin"
    _description = "Eshop With Image Mixin"

    _eshop_image_fields = []

    image_write_date = fields.Datetime(readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        now = fields.Datetime.now()
        for vals in vals_list:
            image_write_date = False
            if any([vals.get(field) for field in self._eshop_image_fields]):
                image_write_date = now
            vals.update({"image_write_date": image_write_date})
        return super().create(vals_list)

    def write(self, vals):
        # Detect image modification before writing to database
        image_fields = set(self._eshop_image_fields)
        modified_image_fields = image_fields.intersection(vals.keys())

        if modified_image_fields:
            image_write_date = False
            if any([vals.get(field) for field in self._eshop_image_fields]):
                image_write_date = fields.Datetime.now()
            vals["image_write_date"] = image_write_date

        # Product template changed > propagate to variant
        if modified_image_fields and self._name == "product.template":
            self.product_variant_ids.write({"image_write_date": image_write_date})

        return super().write(vals)

    # Overload section
    @api.model
    def _get_eshop_fields(self):
        result = super()._get_eshop_fields()
        result = [x for x in result if "image" not in x]
        result.append("image_write_date")
        return result
