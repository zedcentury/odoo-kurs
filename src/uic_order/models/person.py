# from odoo import models, fields
#
#
# class Person(models.Model):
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
#     _inherits = {"order.person": "person_id"}
#
#     person_id = fields.Many2one("order.person", required=True, ondelete="restrict")
#     customer_code = fields.Char()
#
#
# class Vendor(models.Model):
#     _name = "order.vendor"
#     _inherits = {"order.person": "person_id"}
#
#     person_id = fields.Many2one("order.person", required=True, ondelete="restrict")
#     vendor_code = fields.Char()
#
#
# class Teacher(models.Model):
#     _name = "order.teacher"
#     _inherit = "order.person"
#
#     vendor_code = fields.Char()
#
#
# class Student(models.Model):
#     _name = "order.student"
#     _inherit = "order.person"
#
#     vendor_code = fields.Char()
