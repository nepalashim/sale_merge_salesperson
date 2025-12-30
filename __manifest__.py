{
    "name": "Merge Salesperson on Quotations",
    "version": "17.0.1.0.0",
    "category": "Sales",
    "summary": "Bulk update salesperson on multiple quotations",
    "description": """
This module allows Sales users to bulk update the salesperson
on multiple quotations using a wizard from the Actions menu.
""",
    "author": "Ashim Nepal",
    "website": "",
    "license": "LGPL-3",
    "depends": [
        "sale",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/server_action.xml",
        "views/wizard_view.xml",
        # "views/action_binding.xml",
    ],
    "installable": True,
    "application": False,
}
