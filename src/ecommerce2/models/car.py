from odoo import models, fields



class Car(models.Model):
    _name = "ecommerce.car"
    _description = "Car"

    name = fields.Char()
    description = fields.Text()
    detail_ids = fields.One2many("ecommerce.car.detail", "car_id")


class CarDetail(models.Model):
    _name = "ecommerce.car.detail"
    _description = "Car Detail"

    car_id = fields.Many2one("ecommerce.car")
    name = fields.Char()
