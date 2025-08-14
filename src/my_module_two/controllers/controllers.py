# -*- coding: utf-8 -*-
# from odoo import http


# class MyModuleTwo(http.Controller):
#     @http.route('/my_module_two/my_module_two', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/my_module_two/my_module_two/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('my_module_two.listing', {
#             'root': '/my_module_two/my_module_two',
#             'objects': http.request.env['my_module_two.my_module_two'].search([]),
#         })

#     @http.route('/my_module_two/my_module_two/objects/<model("my_module_two.my_module_two"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('my_module_two.object', {
#             'object': obj
#         })

