# Copyright (c) 2026, Abhinav Pandey and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Vehicle(Document):

    def validate(self):
        self.validate_year()
        self.validate_license_plate()

    def validate_year(self):
        if self.year and self.year < 1886:
            frappe.throw("Please enter a valid vehicle year.")

    def validate_license_plate(self):
        if not self.license_plate:
            return

        existing_vehicle = frappe.db.exists(
            "Vehicle",
            {
                "license_plate": self.license_plate,
                "name": ["!=", self.name or ""]
            }
        )

        if existing_vehicle:
            frappe.throw(
                "This License Plate is already registered."
            )
