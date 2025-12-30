from odoo import models, fields

class MergeSalespersonWizard(models.TransientModel):
    _name = 'merge.salesperson.wizard'
    _description = 'Merge Salesperson on Quotations'

    salesperson_id = fields.Many2one(
        'res.users',
        string='Salesperson',
        required=True
    )

    def action_confirm(self):
        active_ids = self.env.context.get('active_ids', [])
        if active_ids:
            orders = self.env['sale.order'].browse(active_ids)
            orders.write({
                'user_id': self.salesperson_id.id
            })
        return {'type': 'ir.actions.act_window_close'}
