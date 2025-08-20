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
        for record in self: # ['Mercedes', 'BMW']
            detail_text = ""
            for detail in record.detail_ids: # ['Balon', 'Oyna']
                detail_text += detail.name + ", "

            record.detail_text = detail_text

    def _compute_detail_text2(self):
        for record in self:


            self.env["ecommerce.car.detail"].search(domain=["|", ("price", "<", 1000), ("price", ">", 2000)])  # bAloN



class CarDetail(models.Model):
    _name = "ecommerce.car.detail"
    _description = "Car Detail"
    _order = "name"

    car_id = fields.Many2one("ecommerce.car")
    name = fields.Char()
    price = fields.Float()
    color = fields.Selection([
        ("red", "Red"),
        ("white", "White")
    ])

    car_name = fields.Char(compute="_compute_car_name", store=True)

    @api.depends("car_id.name")
    def _compute_car_name(self):
        for record in self:
            record.car_name = record.car_id.name
