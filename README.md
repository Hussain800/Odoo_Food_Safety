# Food Safety for Odoo 19

Dubai Food Safety Inspection is a custom Odoo 19 module for managing food establishments, inspections, findings, certificates, and violation tags.

## Features

- Establishment registry with risk levels and trade license tracking
- Inspection workflow with scores, status, and inspector assignment
- Findings management with severity, status, due dates, and violation tags
- Certificates linked to establishments and inspection outcomes
- Demo data for a fast local hackathon-style setup
- Custom kanban, list, form, search, and backend styling for a better UI

## Module Technical Name

`food_safety`

## Supported Version

Odoo `19.0`

## Included Models

- `food.establishment`
- `food.inspection`
- `food.finding`
- `food.certificate`
- `food.violation.tag`

## Installation

1. Copy this module into a custom addons path.
2. Ensure the addons path is included in `odoo.conf`.
3. Restart Odoo.
4. Update the apps list.
5. Install the `Dubai Food Safety Inspection` module.

Example update command:

```powershell
python .\odoo-bin --config=.\odoo.conf -d odoominance -u food_safety
```

## Repository Layout

```text
food_safety/
|-- data/
|-- models/
|-- security/
|-- static/
|   `-- src/
|       `-- scss/
`-- views/
```

## Development Notes

- Built and tested locally on Windows with Python 3.11
- Intended for a local Odoo 19 development environment
- Demo data is included in the manifest for quick setup

## License

This module is distributed under `LGPL-3`, matching the module manifest.
