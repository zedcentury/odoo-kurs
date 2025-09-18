from odoo import models, fields


class ProductPriceChange(models.TransientModel):
    _name = "cm.product.price.change.wizard"
    _description = "Product Price Change Wizard"

    product_id = fields.Many2one("cm.product", required=True, readonly=True)
    percent = fields.Float(required=True)

    def action_apply(self):
        product_price = self.product_id.price

        extra = product_price * self.percent / 100

        result_price = product_price + extra

        self.product_id.write({"price": result_price})
