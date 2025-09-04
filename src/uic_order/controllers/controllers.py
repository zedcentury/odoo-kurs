# -*- coding: utf-8 -*-
# from odoo import http


# class Order(http.Controller):
#     @http.route('/order/order', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/order/order/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('order.listing', {
#             'root': '/order/order',
#             'objects': http.request.env['order.order'].search([]),
#         })

#     @http.route('/order/order/objects/<model("order.order"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('order.object', {
#             'object': obj
#         })

