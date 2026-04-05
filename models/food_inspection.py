from odoo import api, fields, models


class FoodInspection(models.Model):
    _name = "food.inspection"
    _description = "Food Inspection"
    _order = "inspection_date desc, id desc"

    name = fields.Char(
        required=True,
        copy=False,
        default=lambda self: self.env["ir.sequence"].next_by_code("food.inspection") or "New",
    )
    establishment_id = fields.Many2one("food.establishment", required=True, ondelete="cascade")
    inspector_id = fields.Many2one("res.users", string="Inspector", default=lambda self: self.env.user)
    inspection_date = fields.Date(default=fields.Date.context_today, required=True)
    status = fields.Selection(
        [
            ("draft", "Draft"),
            ("in_progress", "In Progress"),
            ("passed", "Passed"),
            ("failed", "Failed"),
            ("closed", "Closed"),
        ],
        default="draft",
        required=True,
    )
    score = fields.Float(default=0.0)
    overall_score = fields.Float(
        compute="_compute_overall_score",
        store=True,
        readonly=False,
        help="Stored for compatibility with earlier module iterations and reporting.",
    )
    notes = fields.Text()
    finding_ids = fields.One2many("food.finding", "inspection_id", string="Findings")
    certificate_ids = fields.One2many("food.certificate", "inspection_id", string="Certificates")
    finding_count = fields.Integer(compute="_compute_related_counts")
    certificate_count = fields.Integer(compute="_compute_related_counts")
    critical_finding_count = fields.Integer(compute="_compute_related_counts")

    @api.depends("score")
    def _compute_overall_score(self):
        for record in self:
            record.overall_score = record.score or 0.0

    @api.depends("finding_ids", "finding_ids.severity", "certificate_ids")
    def _compute_related_counts(self):
        for record in self:
            record.finding_count = len(record.finding_ids)
            record.certificate_count = len(record.certificate_ids)
            record.critical_finding_count = len(record.finding_ids.filtered(lambda finding: finding.severity == "critical"))

    def action_mark_in_progress(self):
        self.write({"status": "in_progress"})

    def action_mark_passed(self):
        self.write({"status": "passed"})

    def action_mark_failed(self):
        self.write({"status": "failed"})

    def action_mark_closed(self):
        self.write({"status": "closed"})

    def action_view_findings(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("food_safety.action_food_finding")
        action["domain"] = [("inspection_id", "=", self.id)]
        action["context"] = {
            "default_inspection_id": self.id,
            "default_establishment_id": self.establishment_id.id,
        }
        return action

    def action_view_certificates(self):
        self.ensure_one()
        action = self.env["ir.actions.actions"]._for_xml_id("food_safety.action_food_certificate")
        action["domain"] = [("inspection_id", "=", self.id)]
        action["context"] = {
            "default_inspection_id": self.id,
            "default_establishment_id": self.establishment_id.id,
        }
        return action
