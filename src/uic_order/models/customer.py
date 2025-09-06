from odoo import models, fields, api


class Customer(models.Model):
    _name = "order.customer"
    _description = "Customer"
    # _rec_name = "short_name"

    full_name = fields.Char(required=True, string="Full Name")
    short_name = fields.Char()
    status = fields.Selection([
        ('auth', 'Auth'),
        ('no_auth', 'No Auth'),
    ], default='no_auth')
    age = fields.Integer(default=20)
    sequence = fields.Integer()
    is_active = fields.Boolean()

    def _compute_display_name(self):
        for record in self:
            record.display_name = f"{record.short_name} - {record.id}"

    @api.model_create_multi
    def create(self, vals_list):
        """
        [
            {
                'full_name': 'Komil Samandarov'
            }
        ]
        """
        for vals in vals_list:
            if vals.get('short_name'):
                continue

            """
            "Komil Samandarov" -> ["Komil", "Samandarov"]
            """
            full_name_list = vals.get("full_name").split()
            short_name = ""
            for item in full_name_list:
                short_name += item[0].upper()

            vals['short_name'] = short_name

            """
            {
                'full_name': 'Komil Samandarov',
                'short_name': 'KS'
            }
            """

        return super().create(vals_list)

