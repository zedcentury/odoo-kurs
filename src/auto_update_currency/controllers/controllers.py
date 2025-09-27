# -*- coding: utf-8 -*-
# from odoo import http


# class AutoUpdateCurrency(http.Controller):
#     @http.route('/auto_update_currency/auto_update_currency', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/auto_update_currency/auto_update_currency/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('auto_update_currency.listing', {
#             'root': '/auto_update_currency/auto_update_currency',
#             'objects': http.request.env['auto_update_currency.auto_update_currency'].search([]),
#         })

#     @http.route('/auto_update_currency/auto_update_currency/objects/<model("auto_update_currency.auto_update_currency"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('auto_update_currency.object', {
#             'object': obj
#         })

