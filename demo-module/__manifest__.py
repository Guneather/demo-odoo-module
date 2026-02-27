{
    "name": "Demo Module",
    "author": "Jevon",
    "version": "1.0",
    "category": "Demo",
    "summary": "A demo module for testing submodules.",
    "description": """
        This is a demo module to test submodule functionality in Odoo.
    """,
    "depends": [
        "base",
    ],
    "data": [
        "views/demo_view.xml",
        "security/ir.model.access.csv",
    ],
    "installable": True,
    "auto_install": False,
}