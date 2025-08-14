from odoo import models, fields


class Student(models.Model):
    _name = "school.student"
    _description = "Talaba ma'lumoti"

    name = fields.Char(required=True, copy=False)
    bio = fields.Text(translate=True)
    age = fields.Integer(default=18)
    grade = fields.Float(help="O'qishni tugatganda oladigan ball")
    birth_date = fields.Date(string="Tug'ilgan kuni")
    registration_date = fields.Datetime(default=fields.Datetime.now(), readonly=True)
    gender = fields.Selection([
        ("male", "Male"),
        ("female", "Female")
    ])
