from odoo import models, fields



class Country(models.Model):
    _name = "order.country"
    _description = "Country"

    name = fields.Char()


class State(models.Model):
    _name = "order.state"
    _description = "State"

    country_id = fields.Many2one("order.country")
    name = fields.Char()


class District(models.Model):
    _name = "order.district"
    _description = "District"

    state_id = fields.Many2one("order.state")
    name = fields.Char()