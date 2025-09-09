from odoo import models, fields, api


class Customer(models.Model):
    _name = "order.customer"
    _description = "Customer"
    # _rec_name = "short_name"

    country_id = fields.Many2one("order.country")
    state_id = fields.Many2one("order.state", domain='[("country_id", "=", country_id)]')
    district_id = fields.Many2one("order.district", domain='[("state_id", "=", state_id)]')

    full_name = fields.Char(required=True, string="Full Name")
    is_greater_than_18 = fields.Boolean()
    short_name = fields.Char(readonly=True, required=False)
    status = fields.Selection([
        ('auth', 'Auth'),
        ('no_auth', 'No Auth'),
    ], default='no_auth')
    age = fields.Integer(default=20)
    sequence = fields.Integer()
    is_active = fields.Boolean()

    is_identification = fields.Boolean()

    def action_identification(self):
        self.is_identification = True

    def action_unidentification(self):
        self.is_identification = False

    @api.onchange("country_id")
    def _onchange_country(self):
        self.state_id = False
        self.district_id = False

    @api.onchange("state_id")
    def _onchange_country(self):
        self.district_id = False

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

    order_ids = fields.One2many("order.order", "customer_id")
    draft_order_ids = fields.One2many("order.order", "customer_id", domain='[("state", "=", state)]')

    state = fields.Selection([
        ("new", "New"),
        ("potensial", "Potensial"),
        ("loyal", "Loyal"),
        ("archive", "Archive"),
    ], default="new", required=True)

    def action_set_archive(self):
        self.state = "archive"

    def action_set_unarchive(self):
        self.state = "new"
