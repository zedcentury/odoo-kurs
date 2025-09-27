# -*- coding: utf-8 -*-

from odoo import models, api
import requests


class Currency(models.Model):
    _inherit = "res.currency"

    @api.model
    def _update_currencies(self):
        response = requests.get("https://cbu.uz/uz/arkhiv-kursov-valyut/json/")
        data = response.json()
        dollar = tuple(filter(lambda x: x["Code"] == "840", data))[0]
        rate = float(dollar["Rate"])

        uzs_currency = self.env.ref("base.UZS")

        self.env["res.currency.rate"].create({
            "currency_id": uzs_currency.id,
            "company_rate": rate
        })
