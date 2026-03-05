/** @odoo-module **/

import { jsonrpc } from "@web/core/network/rpc_service";

function bindWhatsappCartButton() {
    const button = document.querySelector(".o_whatsapp_cart_btn");
    if (!button) {
        return;
    }

    button.addEventListener("click", async (ev) => {
        ev.preventDefault();
        try {
            const result = await jsonrpc("/shop/whatsapp_cart_url", {});
            if (result?.url) {
                window.open(result.url, "_blank");
                return;
            }
            alert(result?.error || "No fue posible generar el enlace de WhatsApp.");
        } catch (_error) {
            alert("Ocurrió un error al generar el enlace de WhatsApp.");
        }
    });
}

if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", bindWhatsappCartButton);
} else {
    bindWhatsappCartButton();
}
