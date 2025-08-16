# -*- coding: utf-8 -*-
# from odoo import http


# class Country(http.Controller):
#     @http.route('/country/country', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/country/country/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('country.listing', {
#             'root': '/country/country',
#             'objects': http.request.env['country.country'].search([]),
#         })

#     @http.route('/country/country/objects/<model("country.country"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('country.object', {
#             'object': obj
#         })

