# -*- coding: utf-8 -*-
# from odoo import http


# class UicTask(http.Controller):
#     @http.route('/uic_task/uic_task', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/uic_task/uic_task/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('uic_task.listing', {
#             'root': '/uic_task/uic_task',
#             'objects': http.request.env['uic_task.uic_task'].search([]),
#         })

#     @http.route('/uic_task/uic_task/objects/<model("uic_task.uic_task"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('uic_task.object', {
#             'object': obj
#         })

