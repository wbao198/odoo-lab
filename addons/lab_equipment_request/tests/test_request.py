from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase, new_test_user


class TestEquipmentRequest(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Request = cls.env['lab.equipment.request']
        cls.category = cls.env.ref('lab_equipment.category_computers')
        cls.requester = new_test_user(
            cls.env, login='req_user', groups='base.group_user')
        cls.other_user = new_test_user(
            cls.env, login='other_user', groups='base.group_user')
        cls.manager = new_test_user(
            cls.env, login='req_manager',
            groups='base.group_user,lab_equipment_request.group_request_manager')

    def _create(self, user=None, **overrides):
        vals = {
            'equipment_name': 'Laptop',
            'category_id': self.category.id,
            'quantity': 2,
            'estimated_unit_price': 15000000,
        }
        vals.update(overrides)
        return self.Request.with_user(user or self.requester).create(vals)

    def test_sequence_and_total(self):
        req = self._create()
        self.assertTrue(req.name.startswith('REQ/'))
        self.assertEqual(req.state, 'draft')
        self.assertEqual(req.total_estimate, 30000000)

    def test_submit_and_approve(self):
        req = self._create()
        req.action_submit()
        self.assertEqual(req.state, 'submitted')
        req.with_user(self.manager).action_approve()
        self.assertEqual(req.state, 'approved')
        self.assertEqual(req.approver_id, self.manager)
        self.assertTrue(req.decision_date)

    def test_reject(self):
        req = self._create()
        req.action_submit()
        req.with_user(self.manager).action_reject()
        self.assertEqual(req.state, 'rejected')

    def test_requester_cannot_approve(self):
        req = self._create()
        req.action_submit()
        with self.assertRaises(AccessError):
            req.with_user(self.requester).action_approve()

    def test_manager_cannot_approve_own_request(self):
        req = self._create(user=self.manager)
        req.with_user(self.manager).action_submit()
        with self.assertRaises(UserError):
            req.with_user(self.manager).action_approve()

    def test_cannot_approve_draft(self):
        req = self._create()
        with self.assertRaises(UserError):
            req.with_user(self.manager).action_approve()

    def test_cannot_write_state_directly(self):
        req = self._create()
        with self.assertRaises(UserError):
            req.write({'state': 'approved'})

    def test_cannot_edit_after_submit(self):
        req = self._create()
        req.action_submit()
        with self.assertRaises(UserError):
            req.write({'quantity': 10})

    def test_user_sees_only_own_requests(self):
        req = self._create()
        found = self.Request.with_user(self.other_user).search([('id', '=', req.id)])
        self.assertFalse(found)
        found = self.Request.with_user(self.manager).search([('id', '=', req.id)])
        self.assertEqual(found, req)

    def test_internal_cannot_delete(self):
        req = self._create()
        with self.assertRaises(AccessError):
            req.with_user(self.requester).unlink()