

# class OpCourse(models.Model):
#     _inherit = 'op.course'  # Inherit Course model

#     product_id = fields.Many2one('product.product', string="Related Product", readonly=True)

#     @api.model
#     def create(self, vals):
#         # First create the course
#         course = super(OpCourse, self).create(vals)

#         # Determine price (replace 'fees_amount' with your real field if exists)
#         price = vals.get('fees_amount', 0.0) if 'fees_amount' in vals else 0.0

#         # Create related product
#         product_vals = {
#             'name': f"Admission Fees for {course.name}",
#             'list_price': price,
#             'default_code': course.code or '',
#             'type': 'service',
#         }
#         product = self.env['product.product'].create(product_vals)

#         # Link product to course
#         course.product_id = product.id

#         return course

#     def write(self, vals):
#         res = super(OpCourse, self).write(vals)

#         for course in self:
#             price = vals.get('fees_amount', getattr(course, 'fees_amount', 0.0))

#             if course.product_id:
#                 # Update existing product
#                 course.product_id.write({
#                     'name': f" Admission Fees for {course.name}",
#                     'list_price': price,
#                     'default_code': course.code or '',
#                 })
#             else:
#                 # Create new product if missing
#                 product_vals = {
#                     'name': f"Admission Fees for {course.name}",
#                     'list_price': price,
#                     'default_code': course.code or '',
#                     'type': 'service',
#                 }
#                 product = self.env['product.product'].create(product_vals)
#                 course.product_id = product.id

#         return res
from odoo import models, fields, api

class OpCourse(models.Model):
    _inherit = 'op.course'

    product_id = fields.Many2one('product.product', string="Related Product", readonly=True)
    fees_amount = fields.Float("Fees Amount", default=0.0)  # Sale Price
    cost_amount = fields.Float("Cost Amount", default=0.0)  # Cost Price

    @api.model
    def create(self, vals):
        course = super(OpCourse, self).create(vals)

        price = vals.get('fees_amount', course.fees_amount or 0.0)
        cost = vals.get('cost_amount', course.cost_amount or 0.0)

        product_vals = {
            'name': f"Admission Fees for {course.name}",
            'list_price': price,
            'type': 'service',
            'default_code': course.code or '',
        }
        product = self.env['product.product'].create(product_vals)

        # Update cost with sudo to avoid access rights issues
        product.sudo().write({'standard_price': cost})

        course.product_id = product.id
        return course

    def write(self, vals):
        res = super(OpCourse, self).write(vals)

        for course in self:
            price = vals.get('fees_amount', course.fees_amount or 0.0)
            cost = vals.get('cost_amount', course.cost_amount or 0.0)

            if course.product_id:
                course.product_id.write({
                    'name': f"Admission Fees for {course.name}",
                    'list_price': price,
                    'default_code': course.code or '',
                })
                # Update cost with sudo
                course.product_id.sudo().write({'standard_price': cost})
            else:
                product_vals = {
                    'name': f"Admission Fees for {course.name}",
                    'list_price': price,
                    'type': 'service',
                    'default_code': course.code or '',
                }
                product = self.env['product.product'].create(product_vals)
                product.sudo().write({'standard_price': cost})
                course.product_id = product.id

        return res
