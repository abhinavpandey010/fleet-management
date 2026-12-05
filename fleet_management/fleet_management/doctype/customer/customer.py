# Copyright (c) 2026, Abhinav Pandey and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Customer(Document):

    def validate(self):
        self.validate_phone_number()

    def validate_phone_number(self):
        phone = (self.phone_number or "").strip()

        if not phone:
            frappe.throw("Phone Number is required.")

        if not phone.replace("+", "").replace("-", "").replace(" ", "").isdigit():
            frappe.throw("Please enter a valid phone number.")
