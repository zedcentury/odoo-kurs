from odoo import models, fields


class Order(models.Model):
    _name = "service.order"
    _description = "Order"

    """
    draft, received, in_progress, diagnosed, done, cancelled
    """

    center_id = fields.Many2one("service.center")
    state = fields.Selection([
        ("draft", "Draft"),
        ("received", "Received"),
        ("diagnosed", "Diagnosed"),
        ("in_progress", "In progress"),
        ("done", "Done"),
        ("cancelled", "Cancelled"),
    ], default="draft", required=True)
