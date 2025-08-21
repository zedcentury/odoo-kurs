import random

from odoo import models, fields, api


class Car(models.Model):
    _name = "ecommerce.car"
    _description = "Car"

    name = fields.Char()
    description = fields.Text()
    detail_ids = fields.One2many("ecommerce.car.detail", "car_id")
    detail_count = fields.Integer(compute="_compute_detail_count", store=True)

    detail_text = fields.Char(compute="_compute_detail_text")
    detail_text2 = fields.Char(compute="_compute_detail_text2")

    @api.depends("detail_ids.color")
    def _compute_detail_count(self):
        for record in self:
            print(record.description)

            record.detail_count = len(record.detail_ids)

    def _compute_detail_text(self):
        for record in self:  # ['Mercedes', 'BMW']
            detail_text = ""
            for detail in record.detail_ids:  # ['Balon', 'Oyna']
                detail_text += detail.name + ", "

            record.detail_text = detail_text

    def _compute_detail_text2(self):
        for record in self:
            record.detail_text2 = ", ".join([detail.name for detail in self.env["ecommerce.car.detail"].search(
                domain=[("car_id", "=", record.id)])])

    def count_details(self):
        pass
        # details = self.env["ecommerce.car.detail"].search([("color", "=", "red"), ("car_id", "=", self.id)])
        # for detail in details:
        #     print(detail.name)
        #
        # detail_count = self.env["ecommerce.car.detail"].search_count([("car_id", "=", self.id)])
        # print("detail_count:", detail_count)

        # self.env["ecommerce.car.detail"].create({
        #     "car_id": self.id,
        #     "name": f"Detal {random.randint(1, 100)}",
        #     "color": "white"
        # })

        # self.env["ecommerce.car.detail"].create([
        #     {
        #         "car_id": self.id,
        #         "name": f"Qism {random.randint(100, 200)}",
        #         "color": "red"
        #     } for _ in range(20)
        # ])

        # details = self.env["ecommerce.car.detail"].search([("car_id", "=", self.id)])
        # details.write({"color": "black"})

        # for detail in details:
        #     detail.write({"color": random.choice(["black", "white", "red"])})

        # details = self.env["ecommerce.car.detail"].search([("car_id", "=", self.id)])
        # details.unlink()



class CarDetail(models.Model):
    _name = "ecommerce.car.detail"
    _description = "Car Detail"
    _order = "name"

    car_id = fields.Many2one("ecommerce.car")
    name = fields.Char()
    price = fields.Float()
    color = fields.Selection([
        ("red", "Red"),
        ("white", "White"),
        ("black", "Black")
    ])

    car_name = fields.Char(compute="_compute_car_name", store=True)

    @api.depends("car_id.name")
    def _compute_car_name(self):
        for record in self:
            record.car_name = record.car_id.name
