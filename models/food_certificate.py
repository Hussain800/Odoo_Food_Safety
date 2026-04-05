from odoo import api, fields, models


class FoodCertificate(models.Model):
    _name = "food.certificate"
    _description = "Food Certificate"
    _order = "issue_date desc, id desc"

    name = fields.Char(
        string="Certificate No.",
        required=True,
        copy=False,
        default=lambda self: self.env["ir.sequence"].next_by_code("food.certificate") or "New",
    )
    establishment_id = fields.Many2one("food.establishment", required=True, ondelete="cascade")
    inspection_id = fields.Many2one("food.inspection", ondelete="set null")
    issue_date = fields.Date(default=fields.Date.context_today, required=True)
    expiry_date = fields.Date(required=True)
    status = fields.Selection(
        [
            ("draft", "Draft"),
            ("active", "Active"),
            ("expired", "Expired"),
            ("revoked", "Revoked"),
        ],
        default="draft",
        required=True,
    )
    notes = fields.Text()
    is_expired = fields.Boolean(compute="_compute_is_expired")

    _name_unique = models.Constraint(
        "unique(name)",
        "The certificate number must be unique.",
    )

    @api.depends("expiry_date")
    def _compute_is_expired(self):
        today = fields.Date.today()
        for record in self:
            record.is_expired = bool(record.expiry_date and record.expiry_date < today)
