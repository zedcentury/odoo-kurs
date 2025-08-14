from odoo import models, fields


class Category(models.Model):
    _name = "ecommerce.category"
    _description = "Category"

    name = fields.Char()
    description = fields.Text()
    product_ids = fields.One2many("ecommerce.product", inverse_name="category_id")
