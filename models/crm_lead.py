from odoo import fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    x_score_complejidad = fields.Integer(
        string="Score Complejidad",
        help="Score bruto de complejidad calculado por el Motor Comercial (3-48).",
    )
    x_factor_ajuste = fields.Float(
        string="Factor Ajuste Manual",
        default=1.0,
        help="Ajuste comercial manual del experto. Rango sugerido 0.80-1.30.",
    )
    x_eval_detalle = fields.Text(
        string="Detalle Evaluación",
        help="JSON con el desglose de dimensiones de complejidad y los 3 escenarios.",
    )
