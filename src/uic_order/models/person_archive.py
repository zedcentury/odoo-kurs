# from odoo import models, fields
#
#
# class Person(models.AbstractModel):
#     _name = "order.person"
#     _description = "Person"
#
#     first_name = fields.Char(required=True)
#     last_name = fields.Char(required=True)
#     phone = fields.Char()
#     email = fields.Char()
#     address = fields.Text()
#     short_name = fields.Char()
#
#
# class Customer(models.Model):
#     _name = "order.customer"
#     _inherit = "order.person"
#
#     customer_code = fields.Char()
#
#
#
# class Vendor(models.Model):
#     _name = "order.vendor"
#     _inherit = "order.person"
#
#     vendor_code = fields.Char()
