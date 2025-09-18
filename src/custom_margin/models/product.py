from odoo import models, fields, Command


class Product(models.Model):
    _name = "cm.product"
    _description = "Product"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True)
    price = fields.Float(required=True, tracking=True)
    detail_ids = fields.One2many("cm.product.detail", "product_id", string="Product Details")
    is_published = fields.Boolean(default=False)

    def action_change_price(self):
        return {
            "type": "ir.actions.act_window",
            "name": "Change Price",
            "res_model": "cm.product.price.change.wizard",
            "view_mode": "form",
            "view_id": self.env.ref("custom_margin.product_price_change_form").id,
            "target": "new",
            "context": {
                "default_product_id": self.id,
                "default_percent": 20
            }
        }

    def action_publish(self):
        details = []
        for detail in self.detail_ids:
            if detail.price <= 0:
                details.append(detail)

        if details:
            return {
                "type": "ir.actions.act_window",
                "name": "Check Publish",
                "res_model": "cm.check.publish.wizard",
                "view_mode": "form",
                "view_id": self.env.ref("custom_margin.view_cm_check_publish_wizard_form").id,
                "target": "new",
                "context": {
                    "default_product_id": self.id,
                    "default_line_ids": [
                        Command.create({
                            "detail_id": detail.id,
                            "price": detail.price
                        }) for detail in details
                    ]
                }
            }

        self.write({"is_published": True})


class ProductDetail(models.Model):
    _name = "cm.product.detail"
    _description = "Product Detail"

    product_id = fields.Many2one("cm.product", required=True, ondelete="cascade")
    name = fields.Char(required=True)
    price = fields.Float()
