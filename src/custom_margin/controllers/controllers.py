# -*- coding: utf-8 -*-
# from odoo import http


# class CustomMargin(http.Controller):
#     @http.route('/custom_margin/custom_margin', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/custom_margin/custom_margin/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('custom_margin.listing', {
#             'root': '/custom_margin/custom_margin',
#             'objects': http.request.env['custom_margin.custom_margin'].search([]),
#         })

#     @http.route('/custom_margin/custom_margin/objects/<model("custom_margin.custom_margin"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('custom_margin.object', {
#             'object': obj
#         })

