{
    "name": "Simplefy · Evaluación Comercial",
    "version": "19.0.1.0.0",
    "summary": "Campos de evaluación de complejidad para el Motor Comercial (CRM + cotización).",
    "description": """
Convierte en módulo versionado los campos antes creados a mano (Studio/manual) que usa
el Motor Comercial Simplefy. Al instalar, Odoo adopta los campos manuales existentes del
mismo nombre y modelo, preservando los datos. Hace el sistema upgrade-safe.

Campos:
- crm.lead.x_score_complejidad (Integer)
- crm.lead.x_factor_ajuste (Float, default 1.0)
- crm.lead.x_eval_detalle (Text, JSON con dimensiones + escenarios)
- product.product.x_horas_config (Float, horas base de implementación)
""",
    "author": "Simpledigital",
    "website": "https://simpledigital.cl",
    "category": "Sales/CRM",
    "license": "LGPL-3",
    "depends": ["crm", "sale_management", "product"],
    "data": [],
    "installable": True,
    "application": False,
}
