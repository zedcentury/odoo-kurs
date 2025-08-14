from odoo import models, fields


class Tag(models.Model):
    _name = "ecommerce.tag"
    _description = "Tag"

    name = fields.Char()

