# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Country(models.Model):
    _name = "service.country"
    _description = "Country"

    name = fields.Char()
    district_ids = fields.One2many("service.district", "country_id")
    technician_ids = fields.One2many("service.technician", "country_id")
    technician_count = fields.Integer(compute="_compute_technician_count")

    def _compute_technician_count(self):
        for record in self:
            technician_count = self.env["service.technician"].search_count([
                ("country_id", "=", record.id)
            ])

            print("technician_count:", technician_count)

            # technician_count = self.env["service.technician"].search_count([
            #     ("id", "in", record.technician_ids.ids)
            # ])

            record.technician_count = technician_count


class State(models.Model):
    _name = "service.state"
    _description = "State"

    country_id = fields.Many2one("service.country")
    name = fields.Char()
    center_ids = fields.One2many("service.center", "state_id")


class District(models.Model):
    _name = "service.district"
    _description = "District"

    country_id = fields.Many2one("service.country", related="state_id.country_id", store=True)
    state_id = fields.Many2one("service.state")
    name = fields.Char()


class ServiceCenter(models.Model):
    _name = "service.center"
    _description = "Service Center"

    country_id = fields.Many2one("service.country", related="state_id.country_id", store=True)
    state_id = fields.Many2one("service.state", related="district_id.state_id", store=True)
    district_id = fields.Many2one("service.district")
    name = fields.Char(required=True)


class Technician(models.Model):
    _name = "service.technician"
    _description = "Technician"

    center_id = fields.Many2one("service.center")
    country_id = fields.Many2one("service.country", related="center_id.country_id", store=True)
    name = fields.Char()


class Order(models.Model):
    _name = "service.order"
    _description = "Order"

    name = fields.Char()
    is_warranty = fields.Boolean()
    warranty_days = fields.Integer()

    @api.constrains("is_warranty", "warranty_days")
    def _check_warranty(self):
        for record in self:
            if record.is_warranty and not record.warranty_days:
                raise ValidationError("Kafolat kunini kiritish shart")

















