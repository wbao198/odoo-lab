from odoo import api, fields, models


class LabEquipmentCategory(models.Model):
    _name = 'lab.equipment.category'
    _description = 'Lab Equipment Category'
    _order = 'name'

    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
    equipment_ids = fields.One2many('lab.equipment', 'category_id', string='Equipment')

    _name_unique = models.Constraint(
        'UNIQUE(name)',
        'Category name must be unique.',
    )


class LabEquipment(models.Model):
    _name = 'lab.equipment'
    _description = 'Lab Equipment'
    _order = 'code'

    code = fields.Char(required=True, copy=False)
    name = fields.Char(required=True)
    active = fields.Boolean(default=True)
    category_id = fields.Many2one(
        'lab.equipment.category', string='Category',
        required=True, ondelete='restrict')
    purchase_date = fields.Date()
    quantity = fields.Integer(default=1, required=True)
    currency_id = fields.Many2one(
        'res.currency', string='Currency',
        default=lambda self: self.env.ref('base.VND'), readonly=True)
    unit_price = fields.Monetary(currency_field='currency_id')
    total_value = fields.Monetary(
        compute='_compute_total_value', store=True,
        currency_field='currency_id')
    state = fields.Selection(
        [('available', 'Available'),
         ('in_use', 'In Use'),
         ('maintenance', 'Maintenance')],
        default='available', required=True)

    _code_unique = models.Constraint(
        'UNIQUE(code)',
        'Equipment code must be unique.',
    )
    _quantity_positive = models.Constraint(
        'CHECK(quantity > 0)',
        'Quantity must be greater than 0.',
    )
    _unit_price_non_negative = models.Constraint(
        'CHECK(unit_price >= 0)',
        'Unit price must not be negative.',
    )

    @api.depends('quantity', 'unit_price')
    def _compute_total_value(self):
        for rec in self:
            rec.total_value = rec.quantity * rec.unit_price

    def action_start_use(self):
        self.write({'state': 'in_use'})

    def action_maintenance(self):
        self.write({'state': 'maintenance'})

    def action_available(self):
        self.write({'state': 'available'})