from odoo import models, fields


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    product_standard_price = fields.Float(related="product_id.standard_price")
