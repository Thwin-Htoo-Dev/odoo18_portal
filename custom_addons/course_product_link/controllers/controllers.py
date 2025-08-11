# -*- coding: utf-8 -*-
# from odoo import http


# class CourseProductLink(http.Controller):
#     @http.route('/course_product_link/course_product_link', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/course_product_link/course_product_link/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('course_product_link.listing', {
#             'root': '/course_product_link/course_product_link',
#             'objects': http.request.env['course_product_link.course_product_link'].search([]),
#         })

#     @http.route('/course_product_link/course_product_link/objects/<model("course_product_link.course_product_link"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('course_product_link.object', {
#             'object': obj
#         })

