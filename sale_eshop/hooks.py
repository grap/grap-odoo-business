# Copyright (C) 2026 - Today: GRAP (https://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging

from openupgradelib import openupgrade

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)


def post_init_hook(cr):
    env = api.Environment(cr, SUPERUSER_ID, {})

    _logger.info("Initialization of image_write_date for product.label model ...")
    openupgrade.logged_query(
        env.cr,
        """
            UPDATE product_label
                SET image_write_date = write_date
                WHERE image_write_date is null
                AND id in (
                    SELECT res_id
                    FROM ir_attachment
                    WHERE res_model = 'product.label'
                    AND res_field = 'image_1920'
                );
        """,
    )

    _logger.info("Initialization of image_write_date for product.product model ...")
    openupgrade.logged_query(
        env.cr,
        """
            UPDATE product_product
                SET image_write_date = write_date
                WHERE image_write_date is null
                AND id in (
                    SELECT res_id
                    FROM ir_attachment
                    WHERE res_model = 'product.product'
                    AND res_field = 'image_variant_1920'
                );
        """,
    )

    _logger.info("Initialization of image_write_date for product.template model ...")
    openupgrade.logged_query(
        env.cr,
        """
            UPDATE product_template
                SET image_write_date = write_date
                WHERE image_write_date is null
                AND id in (
                    SELECT res_id
                    FROM ir_attachment
                    WHERE res_model = 'product.template'
                    AND res_field = 'image_1920'
                );
        """,
    )
