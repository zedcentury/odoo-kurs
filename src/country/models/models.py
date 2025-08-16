from odoo import models, fields, api


class Country(models.Model):
    _name = "country.country"
    _description = "Country"

    name = fields.Char()
    region_ids = fields.One2many("country.region", "country_id")
    district_ids = fields.One2many("country.district", "country_id")


class Region(models.Model):
    _name = "country.region"
    _description = "Region"

    country_id = fields.Many2one("country.country")
    name = fields.Char()
    district_ids = fields.One2many("country.district", "region_id")


class District(models.Model):
    _name = "country.district"
    _description = "District"

    country_id = fields.Many2one("country.country", compute="_compute_country_id", store=True)
    region_id = fields.Many2one("country.region")
    name = fields.Char()

    @api.depends("region_id.country_id")
    def _compute_country_id(self):
        for record in self:
            if not record.region_id:
                record.country_id = False
                continue

            if not record.region_id.country_id:
                record.country_id = False
                continue

            record.country_id = record.region_id.country_id.id
