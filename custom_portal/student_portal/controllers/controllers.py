# -*- coding: utf-8 -*-
# from odoo import http


# class StudentPortal(http.Controller):
#     @http.route('/student_portal/student_portal', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/student_portal/student_portal/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('student_portal.listing', {
#             'root': '/student_portal/student_portal',
#             'objects': http.request.env['student_portal.student_portal'].search([]),
#         })

#     @http.route('/student_portal/student_portal/objects/<model("student_portal.student_portal"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('student_portal.object', {
#             'object': obj
#         })

