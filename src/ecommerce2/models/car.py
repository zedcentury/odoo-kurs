import random

from odoo import models, fields, api, Command
from odoo.addons.ecommerce2.const import cars
from odoo.exceptions import ValidationError




class Car(models.Model):
    _name = "ecommerce.car"
    _description = "Car"

    name = fields.Char()
    model = fields.Char()
    description = fields.Text()
    detail_ids = fields.One2many("ecommerce.car.detail", "car_id")
    detail_count = fields.Integer(compute="_compute_detail_count", store=True)

    detail_text = fields.Char(compute="_compute_detail_text")
    detail_text2 = fields.Char(compute="_compute_detail_text2")

    def generate_data(self):
        for car in cars:
            car = self.env["ecommerce.car"].create({
                "name": car,
                "model": "Model"
            })

            random_number = random.randint(10, 50)
            for j in range(random_number):
                self.env["ecommerce.car.detail"].create({
                    "car_id": car.id,
                    "name": f"Detal {i} {j}"
                })

    @api.depends("detail_ids.color")
    def _compute_detail_count(self):
        for record in self:
            record.detail_count = len(record.detail_ids)

    def _compute_detail_text(self):
        for record in self:  # ['Mercedes', 'BMW']
            detail_text = ""
            for detail in record.detail_ids:  # ['Balon', 'Oyna']
                detail_text += detail.name + ", "

            record.detail_text = detail_text

    def _compute_detail_text2(self):
        for record in self:
            # record.detail_text2 = ", ".join([detail.name for detail in self.env["ecommerce.car.detail"].search(
            #     domain=[("car_id", "=", record.id)])])

            print()

            print([detail.name for detail in self.env["ecommerce.car.detail"].search(
                domain=[("car_id", "=", record.id)])])

            record.detail_text2 = self.env["ecommerce.car.detail"].search_count(domain=[("car_id", "=", record.id)])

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

    def delete_red_details(self):
        details = self.env["ecommerce.car.detail"].search([("color", "=", "red")])

        if len(details) == 0:
            raise ValidationError("Qizil rangli detallar yo'q")

        details.unlink()

    black_detail_ids = fields.Many2many("ecommerce.car.detail", compute="_compute_black_detail_ids")

    def _compute_black_detail_ids(self):
        for record in self:
            black_details = self.env["ecommerce.car.detail"].search([("color", "=", "black")])
            black_detail_ids = black_details.ids  # [1, 3, 6, 20]

            # record.black_detail_ids = [
            #     Command.set(black_detail_ids)
            # ]

            record.black_detail_ids = [
                Command.link(black_detail_id) for black_detail_id in black_detail_ids if black_detail_id % 2 == 0
            ]

            # record.black_detail_ids = [
            #     Command.link(black_detail_ids[0])
            # ]

    # _sql_constraints = [
    #     ("name_unique", "UNIQUE (name, model)", "Nom va model birgalikda takrorlanmas bo'lishi kerak")
    # ]

    @api.constrains("name", "model")
    def _check_name_and_model_are_unique(self):
        for record in self:
            car_count = self.env["ecommerce.car"].search_count(
                [("name", "=", record.name), ("model", "=", record.model)])
            if car_count > 1:
                raise ValidationError("Nom va model birgalikda takrorlanmas bo'lishi kerak")

            # print("car_count:", car_count)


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

    car_name = fields.Char(related="car_id.name", store=True)
    # car_name = fields.Char(compute="_compute_car_name", store=True)
    #
    # @api.depends("car_id.name")
    # def _compute_car_name(self):
    #     for record in self:
    #         record.car_name = record.car_id.name
