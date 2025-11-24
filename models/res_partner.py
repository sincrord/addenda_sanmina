from odoo import models, fields

class ResPartner(models.Model):
    _inherit = 'res.partner'

    x_addenda_sanmina = fields.Boolean(
        string="Addenda Sanmina",
        help="Activa la generación de la Addenda Sanmina al timbrar CFDI."
    )
