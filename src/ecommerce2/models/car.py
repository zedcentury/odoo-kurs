from odoo import models, fields, api



class Car(models.Model):
    _name = "ecommerce.car"
    _description = "Car"

    name = fields.Char()
    description = fields.Text()
    detail_ids = fields.One2many("ecommerce.car.detail", "car_id")
    detail_count = fields.Integer(compute="_compute_detail_count", store=True)

    @api.depends("detail_ids.color")
    def _compute_detail_count(self):
        for record in self:
            record.detail_count = len(record.detail_ids.filtered(lambda x: x.color == "red"))


class CarDetail(models.Model):
    _name = "ecommerce.car.detail"
    _description = "Car Detail"

    car_id = fields.Many2one("ecommerce.car")
    name = fields.Char()
    color = fields.Selection([
        ("red", "Red"),
        ("white", "White")
    ])
