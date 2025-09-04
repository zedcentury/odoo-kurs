# from odoo import models, fields
#
#
#
# class Product(models.Model):
#     _name = "product.product"
#     _inherit = ["product.product", "mail.thread"]
#
#     sale_count = fields.Integer(compute="_compute_sale_count")
#
#     def _compute_sale_count(self):
#         for record in self:
#             orders = self.env["order.order"].search([("product_id", "=", record.id)])
#
#             sale_count_sum = 0
#             for order in orders:
#                 sale_count_sum += order.sale_count or 0
#
#             record.sale_count = sale_count_sum
#
#
#
