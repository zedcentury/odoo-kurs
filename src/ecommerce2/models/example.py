from odoo import models, fields


class Author(models.Model):
    _name = "library.author"
    _description = "Author"

    name = fields.Char(required=True)
    book_ids = fields.One2many(comodel_name="library.book", inverse_name="author_id", string="Books")


class Book(models.Model):
    _name = "library.book"
    _description = "Book"

    name = fields.Char(required=True)
    author_id = fields.Many2one(comodel_name="library.author", string="Author")
    student_ids = fields.Many2many(comodel_name="library.student", string="borrowed by")


class Student(models.Model):
    _name = "library.student"
    _description = "Student"

    name = fields.Char(required=True)
    borrowed_book_ids = fields.Many2many(comodel_name="library.book", string="Borrowed Books")
