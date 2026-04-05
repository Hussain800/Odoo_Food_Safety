from odoo import api, fields, models


class FoodEstablishment(models.Model):
    _name = "food.establishment"
    _description = "Food Establishment"
    _order = "name"

    name = fields.Char(required=True)
    code = fields.Char(
        required=True,
        copy=False,
        default=lambda self: self.env["ir.sequence"].next_by_code("food.establishment") or "NEW",
    )
    trade_license_no = fields.Char(string="Trade License No.")
    owner_name = fields.Char()
    phone = fields.Char()
    email = fields.Char()
    address = fields.Text()
    cuisine_type = fields.Char()
    risk_level = fields.Selection(
        [
            ("low", "Low"),
            ("medium", "Medium"),
            ("high", "High"),
            ("critical", "Critical"),
        ],
        default="medium",
        required=True,
    )
    active = fields.Boolean(default=True)
    inspection_ids = fields.One2many("food.inspection", "establishment_id", string="Inspections")
    certificate_ids = fields.One2many("food.certificate", "establishment_id", string="Certificates")
    finding_ids = fields.One2many("food.finding", "establishment_id", string="Findings")
    inspection_count = fields.Integer(compute="_compute_counts")
    finding_count = fields.Integer(compute="_compute_counts")
    certificate_count = fields.Integer(compute="_compute_counts")
    latest_inspection_date = fields.Date(compute="_compute_latest_inspection_date")

    _code_unique = models.Constraint(
        "unique(code)",
        "The establishment code must be unique.",
    )

    @api.depends("inspection_ids", "finding_ids", "certificate_ids")
    def _compute_counts(self):
        for record in self:
            record.inspection_count = len(record.inspection_ids)
            record.finding_count = len(record.finding_ids)
            record.certificate_count = len(record.certificate_ids)

    @api.depends("inspection_ids.inspection_date")
    def _compute_latest_inspection_date(self):
        for record in self:
            dates = record.inspection_ids.mapped("inspection_date")
            record.latest_inspection_date = max(dates) if dates else False

    def action_view_inspections(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("food_safety.action_food_inspection")
        action["domain"] = [("establishment_id", "=", self.id)]
        action["context"] = {
            "default_establishment_id": self.id,
        }
        return action

    def action_view_findings(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("food_safety.action_food_finding")
        action["domain"] = [("establishment_id", "=", self.id)]
        action["context"] = {
            "default_establishment_id": self.id,
        }
        return action

    def action_view_certificates(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("food_safety.action_food_certificate")
        action["domain"] = [("establishment_id", "=", self.id)]
        action["context"] = {
            "default_establishment_id": self.id,
        }
        return action
