{
    'name': 'Course Product Link',
    'version': '1.0',
    'summary': 'Automatically create and link Products from Courses',
    'description': """
    This module links OpenEduCat Courses to Products.
    When a course is created or updated, a related product is created/updated automatically.
    """,
    'author': 'Your Name',
    'depends': ['product', 'openeducat_core'],  # openeducat_core for op.course model
    'data': [
        "views/views.xml",
    ],
    'installable': True,
    'application': False,
}
