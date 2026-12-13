from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError

MANAGER_GROUP = 'lab_equipment_request.group_request_manager'


class LabEquipmentRequest(models.Model):
    _name = 'lab.equipment.request'
    _description = 'Equipment Purchase Request'
    _order = 'id desc'

    name = fields.Char(default='New', copy=False, readonly=True)
    requester_id = fields.Many2one(
        'res.users', string='Requester', required=True,
        default=lambda self: self.env.user, copy=False, ondelete='restrict')
    category_id = fields.Many2one(
        'lab.equipment.category', string='Category',
        required=True, ondelete='restrict')
    equipment_name = fields.Char(string='Equipment', required=True)
    reason = fields.Text()
    quantity = fields.Integer(default=1, required=True)
    currency_id = fields.Many2one(
        'res.currency', default=lambda self: self.env.ref('base.VND'),
        readonly=True)
    estimated_unit_price = fields.Monetary(currency_field='currency_id')
    total_estimate = fields.Monetary(
        compute='_compute_total_estimate', store=True,
        currency_field='currency_id')
    state = fields.Selection(
        [('draft', 'Draft'),
         ('submitted', 'Submitted'),
         ('approved', 'Approved'),
         ('rejected', 'Rejected')],
        default='draft', required=True, copy=False)
    approver_id = fields.Many2one('res.users', readonly=True, copy=False)
    decision_date = fields.Datetime(readonly=True, copy=False)

    _quantity_positive = models.Constraint(
        'CHECK(quantity > 0)',
        'Quantity must be greater than 0.',
    )
    _price_non_negative = models.Constraint(
        'CHECK(estimated_unit_price >= 0)',
        'Estimated unit price must not be negative.',
    )

    @api.depends('quantity', 'estimated_unit_price')
    def _compute_total_estimate(self):
        for rec in self:
            rec.total_estimate = rec.quantity * rec.estimated_unit_price

    # ---------- server-side protection ----------
    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            vals['state'] = 'draft'
            if not vals.get('name') or vals['name'] == 'New':
                vals['name'] = (
                    self.env['ir.sequence'].next_by_code('lab.equipment.request')
                    or 'New')
        return super().create(vals_list)

    def write(self, vals):
        if not self.env.context.get('lab_request_transition'):
            if 'state' in vals:
                raise UserError(_('Use the workflow buttons to change the state.'))
            if any(rec.state != 'draft' for rec in self):
                raise UserError(_('Only draft requests can be edited.'))
        return super().write(vals)

    def _is_manager(self):
        return self.env.user.has_group(MANAGER_GROUP)

    def _transition(self, new_state, **extra):
        vals = {'state': new_state}
        vals.update(extra)
        self.with_context(lab_request_transition=True).write(vals)

    # ---------- workflow ----------
    def action_submit(self):
        for rec in self:
            if rec.state != 'draft':
                raise UserError(_('Only draft requests can be submitted.'))
            if rec.requester_id != self.env.user and not self._is_manager():
                raise AccessError(_('Only the requester can submit this request.'))
            rec._transition('submitted')

    def _check_can_decide(self):
        if not self._is_manager():
            raise AccessError(_('Only Equipment Request Managers can approve or reject.'))
        for rec in self:
            if rec.state != 'submitted':
                raise UserError(_('Only submitted requests can be approved or rejected.'))
            if rec.requester_id == self.env.user:
                raise UserError(_('You cannot approve or reject your own request.'))

    def action_approve(self):
        self._check_can_decide()
        for rec in self:
            rec._transition(
                'approved', approver_id=self.env.user.id,
                decision_date=fields.Datetime.now())

    def action_reject(self):
        self._check_can_decide()
        for rec in self:
            rec._transition(
                'rejected', approver_id=self.env.user.id,
                decision_date=fields.Datetime.now())