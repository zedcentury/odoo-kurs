from odoo import fields, models


class CheckPublish(models.TransientModel):
    _name = "cm.check.publish.wizard"
    _description = "Check Publish"

    product_id = fields.Many2one("cm.product", required=True, ondelete="cascade")
    line_ids = fields.One2many("cm.check.publish.line.wizard", "check_publish_id")


class CheckPublishLine(models.TransientModel):
    _name = "cm.check.publish.line.wizard"
    _description = "Check Publish Line"

    check_publish_id = fields.Many2one("cm.check.publish.wizard", required=True, ondelete="cascade")
    detail_id = fields.Many2one("cm.product.detail", required=True, ondelete="cascade")
    price = fields.Float()
