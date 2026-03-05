from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    whatsapp_order_number = fields.Char(
        string="Número de WhatsApp para pedidos",
        help="Formato internacional sin '+', por ejemplo: 51999999999.",
    )
    whatsapp_order_message_prefix = fields.Char(
        string="Prefijo del mensaje de WhatsApp",
        help="Texto inicial opcional para el mensaje del carrito.",
    )
