from odoo import fields, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    x_horas_config = fields.Float(
        string="Horas Config",
        help="Horas base de implementación de este producto, usadas por el Motor Comercial.",
    )
