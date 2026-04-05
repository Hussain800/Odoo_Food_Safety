{
    "name": "Dubai Food Safety Inspection",
    "summary": "Manage food establishments, inspections, findings, certificates, and violation tags.",
    "version": "19.0.1.0.0",
    "category": "Operations",
    "license": "LGPL-3",
    "author": "Local Workspace Recovery",
    "website": "https://www.odoo.com",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "data/food_sequences.xml",
        "data/food_demo_data.xml",
        "views/food_establishment_views.xml",
        "views/food_inspection_views.xml",
        "views/food_finding_views.xml",
        "views/food_certificate_views.xml",
        "views/food_violation_tag_views.xml",
        "views/food_menus.xml",
    ],
    "assets": {
        "web.assets_backend": [
            "food_safety/static/src/scss/food_safety.scss",
        ],
    },
    "application": True,
    "installable": True,
}
