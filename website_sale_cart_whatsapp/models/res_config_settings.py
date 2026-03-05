from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    whatsapp_order_number = fields.Char(
        related="company_id.whatsapp_order_number",
        readonly=False,
        string="Número de WhatsApp para pedidos",
    )
    whatsapp_order_message_prefix = fields.Char(
        related="company_id.whatsapp_order_message_prefix",
        readonly=False,
        string="Prefijo del mensaje de WhatsApp",
    )
