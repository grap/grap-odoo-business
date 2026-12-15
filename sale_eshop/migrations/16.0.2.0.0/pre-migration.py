# Copyright (C) 2026 - Today: GRAP (https://www.grap.coop)
# @author: Sylvain LE GAL
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html).
import logging

from openupgradelib import openupgrade

_logger = logging.getLogger(__name__)


@openupgrade.migrate()
def migrate(env, version):
    _logger.info("[sale_eshop] Set null to image_write_date if no image ...")
    openupgrade.logged_query(
        env.cr,
        """
    UPDATE product_product
        SET image_write_date = null
        WHERE image_write_date is not null
        AND id not in (
            SELECT res_id
            FROM ir_attachment
            WHERE res_model = 'product.product'
            AND res_field = 'image_variant_1920'
        );
    """,
    )
    openupgrade.logged_query(
        env.cr,
        """
    UPDATE product_template
        SET image_write_date = null
        WHERE image_write_date is not null
        AND id not in (
            SELECT res_id
            FROM ir_attachment
            WHERE res_model = 'product.template'
            AND res_field = 'image_1920'
        );
    """,
    )
    openupgrade.logged_query(
        env.cr,
        """
    UPDATE eshop_category
        SET image_write_date = null
        WHERE image_write_date is not null
        AND id not in (
            SELECT res_id
            FROM ir_attachment
            WHERE res_model = 'eshop.category'
            AND res_field = 'image_1920'
        );
    """,
    )
    openupgrade.logged_query(
        env.cr,
        """
    UPDATE product_label
        SET image_write_date = null
        WHERE image_write_date is not null
        AND id not in (
            SELECT res_id
            FROM ir_attachment
            WHERE res_model = 'product.label'
            AND res_field = 'image_1920'
        );
    """,
    )
