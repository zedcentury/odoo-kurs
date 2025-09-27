# -*- coding: utf-8 -*-

from odoo import models, fields


class Group(models.Model):
    _name = 'ec.group'
    _description = 'Group'

    name = fields.Char()
    description = fields.Html()
    student_ids = fields.One2many('ec.student', 'group_id', string='Students')
