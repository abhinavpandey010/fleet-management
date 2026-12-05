# Copyright (c) 2026, Abhinav Pandey and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Driver(Document):

    def validate(self):
        self.validate_license_number()

    def validate_license_number(self):
        if not self.license_number:
            frappe.throw("License Number is required.")

        existing_driver = frappe.db.exists(
            "Driver",
            {
                "license_number": self.license_number,
                "name": ["!=", self.name or ""]
            }
        )

        if existing_driver:
            frappe.throw(
                "This License Number is already registered."
            )
