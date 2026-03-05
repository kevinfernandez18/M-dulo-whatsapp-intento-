import re
from urllib.parse import quote

from odoo import http
from odoo.http import request


class WebsiteSaleCartWhatsappController(http.Controller):
    @http.route("/shop/whatsapp_cart_url", type="json", auth="public", website=True)
    def whatsapp_cart_url(self):
        order = request.website.sale_get_order()
        if not order or not order.order_line.filtered(lambda l: not l.display_type):
            return {"error": "No hay productos en el carrito."}

        company = order.company_id
        number = re.sub(r"\D", "", company.whatsapp_order_number or "")
        if not number:
            return {"error": "No hay un número de WhatsApp configurado en Ajustes."}

        lines = []
        prefix = (company.whatsapp_order_message_prefix or "").strip()
        if prefix:
            lines.append(prefix)

        lines.append("Detalle del carrito:")

        for line in order.order_line.filtered(lambda l: not l.display_type):
            product = line.product_id
            line_label = f"- {product.display_name}"
            if product.default_code:
                line_label += f" | SKU: {product.default_code}"

            variant_values = line.product_template_attribute_value_ids.mapped("name")
            if variant_values:
                line_label += f" | Variante: {', '.join(variant_values)}"

            lines.append(line_label)
            lines.append(f"  Cantidad: {line.product_uom_qty:g}")
            lines.append(f"  Precio unitario: {line.price_unit:.2f}")
            lines.append(f"  Subtotal línea: {line.price_subtotal:.2f}")

        lines.append("")
        lines.append(f"Subtotal: {order.amount_untaxed:.2f}")
        lines.append(f"Impuestos: {order.amount_tax:.2f}")
        lines.append(f"Total: {order.amount_total:.2f}")

        message = "\n".join(lines)
        encoded_message = quote(message)
        url = f"https://wa.me/{number}?text={encoded_message}"
        return {"url": url}
