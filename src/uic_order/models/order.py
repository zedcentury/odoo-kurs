from odoo import models, fields


class Order(models.Model):
    _name = "order.order"
    _description = "Order"

    customer_id = fields.Many2one("order.customer", required=True)
    name = fields.Char(required=True)
    state = fields.Selection([
        ("draft", "Draft"),
        ("confirmed", "Confirmed"),
        ("delivered", "Delivered"),
    ], default="draft", required=True)
