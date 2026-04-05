from odoo import fields, models


class FoodFinding(models.Model):
    _name = "food.finding"
    _description = "Food Finding"
    _order = "inspection_id desc, severity desc, id desc"

    name = fields.Char(required=True)
    inspection_id = fields.Many2one("food.inspection", required=True, ondelete="cascade")
    establishment_id = fields.Many2one(
        "food.establishment",
        related="inspection_id.establishment_id",
        store=True,
        readonly=True,
    )
    severity = fields.Selection(
        [
            ("low", "Low"),
            ("medium", "Medium"),
            ("high", "High"),
            ("critical", "Critical"),
        ],
        default="medium",
        required=True,
    )
    status = fields.Selection(
        [
            ("open", "Open"),
            ("in_progress", "In Progress"),
            ("resolved", "Resolved"),
            ("waived", "Waived"),
        ],
        default="open",
        required=True,
    )
    deadline_date = fields.Date()
    description = fields.Text()
    corrective_action = fields.Text()
    tag_ids = fields.Many2many(
        "food.violation.tag",
        "food_finding_violation_tag_rel",
        "finding_id",
        "tag_id",
        string="Violation Tags",
    )
