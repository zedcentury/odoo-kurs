from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    custom_margin = fields.Float()

    @api.onchange("custom_margin")
    def _onchange_custom_margin(self):
        for line in self.order_line:
            if not self.custom_margin:
                price_unit = line.product_standard_price
            else:
                price_unit = line.product_standard_price * (1 + self.custom_margin / 100)

            line.price_unit = price_unit
