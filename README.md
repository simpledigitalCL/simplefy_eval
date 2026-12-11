# simplefy_eval

Modulo Odoo de Simpledigital que versiona los campos del Motor Comercial (evaluacion de complejidad).

Convierte en campos de modulo (upgrade-safe) los que antes eran manuales/Studio:
- crm.lead: x_score_complejidad, x_factor_ajuste, x_eval_detalle
- product.product: x_horas_config

Sin logica ni vistas: solo define los campos para que sobrevivan upgrades y queden versionados. Al instalar, Odoo adopta los campos manuales existentes del mismo nombre preservando los datos.

Compatibilidad: Odoo 19. Licencia: OPL-1 (propietaria).
