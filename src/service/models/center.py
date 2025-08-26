from odoo import models, fields, Command


class ServiceCenter(models.Model):
    _name = "service.center"
    _description = "Service Center"

    name = fields.Char(required=True)
    order_ids = fields.One2many("service.order", "center_id")
    active_order_ids = fields.Many2many("service.order", compute="_compute_active_order_ids")

    def generate_data(self):
        pass

    def _compute_active_order_ids(self):
        for record in self:
            # active_order_ids = []
            #
            # for order in record.order_ids:
            #     if order.state in ["received", "in_progress", "diagnosed"]:
            #         active_order_ids.append(order.id)

            active_orders = self.env["service.order"].search([("center_id", "=", record.id), ("state", "in", ["received", "diagnosed", "in_progress"])])
            active_order_ids = active_orders.ids

            record.active_order_ids = [
                Command.set(active_order_ids)
            ]

            # record.active_order_ids = [
            #     Command.link(active_order_id) for active_order_id in active_order_ids,
            # ]
