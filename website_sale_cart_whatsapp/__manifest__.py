{
    "name": "Website Sale Cart WhatsApp",
    "summary": "Enviar carrito de eCommerce por WhatsApp",
    "version": "17.0.1.0.0",
    "category": "Website/eCommerce",
    "author": "Custom",
    "license": "LGPL-3",
    "depends": ["website_sale"],
    "data": [
        "views/res_config_settings_views.xml",
        "views/website_sale_cart_templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "website_sale_cart_whatsapp/static/src/js/whatsapp_cart.js",
        ],
    },
    "installable": True,
    "application": False,
}
