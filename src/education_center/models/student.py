from odoo import models, fields


class Student(models.Model):
    _name = "ec.student"
    _description = 'Student'

    group_id = fields.Many2one('ec.group', string='Group', required=True)
    first_name = fields.Char(required=True)
    last_name = fields.Char(required=True)
    bio = fields.Html()
    age = fields.Integer(default=18)

    def _compute_display_name(self):
        for record in self:
            record.display_name = record.first_name + ' ' + record.last_name
