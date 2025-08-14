from odoo import models, fields



class Product(models.Model):
    _name = "ecommerce.product"
    _description = "Product"

    name = fields.Char()
    description = fields.Text()
    category_id = fields.Many2one(string="Category", comodel_name="ecommerce.category", ondelete="set null")
    tag_ids = fields.Many2many("ecommerce.tag")
