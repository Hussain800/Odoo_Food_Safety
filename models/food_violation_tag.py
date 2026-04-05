from odoo import fields, models


class FoodViolationTag(models.Model):
    _name = "food.violation.tag"
    _description = "Food Violation Tag"
    _order = "name"

    name = fields.Char(required=True)
    code = fields.Char(required=True)
    color = fields.Integer(default=0)
    active = fields.Boolean(default=True)
    description = fields.Text()
    finding_ids = fields.Many2many(
        "food.finding",
        "food_finding_violation_tag_rel",
        "tag_id",
        "finding_id",
        string="Findings",
    )

    _code_unique = models.Constraint(
        "unique(code)",
        "The violation tag code must be unique.",
    )
