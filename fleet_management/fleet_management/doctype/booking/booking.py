# Copyright (c) 2026, Abhinav Pandey and contributors
# For license information, please see license.txt



import frappe
from frappe.model.document import Document
from frappe.utils import get_datetime, flt
from datetime import timedelta

ACTIVE_STATUSES = ["Requested", "Confirmed", "In Progress"]


class Booking(Document):

    def validate(self):
        self.calculate_total_amount()
        self.validate_vehicle()
        self.validate_driver()
        self.check_vehicle_conflict()
        self.check_driver_conflict()

    def calculate_total_amount(self):
        duration = flt(self.duration_hours)
        rate = flt(self.hourly_rate)

        if duration <= 0:
            frappe.throw("Duration must be greater than zero.")

        if rate < 0:
            frappe.throw("Hourly Rate cannot be negative.")

        self.total_amount = round(duration * rate, 2)

    def get_booking_interval(self, booking):
        start = get_datetime(
            f"{booking.booking_date} {booking.start_time}"
        )
        end = start + timedelta(
            hours=flt(booking.duration_hours)
        )
        return start, end

    def has_time_overlap(self, existing_booking):
        new_start, new_end = self.get_booking_interval(self)
        old_start, old_end = self.get_booking_interval(existing_booking)

        return new_start < old_end and old_start < new_end

    def validate_vehicle(self):
        if not self.vehicle:
            frappe.throw("Please select a vehicle.")

        vehicle_status = frappe.db.get_value(
            "Vehicle", self.vehicle, "status"
        )

        if not vehicle_status:
            frappe.throw("Selected vehicle does not exist.")

        if vehicle_status == "In Service":
            frappe.throw("This vehicle is currently in service.")

    def validate_driver(self):
        if self.driver:
            enabled = frappe.db.get_value(
                "Driver", self.driver, "enabled"
            )

            if not enabled:
                frappe.throw("This driver is disabled.")

    def check_vehicle_conflict(self):
        if self.status not in ACTIVE_STATUSES:
            return

        bookings = frappe.get_all(
            "Booking",
            filters={
                "vehicle": self.vehicle,
                "status": ["in", ACTIVE_STATUSES],
                "name": ["!=", self.name or ""]
            },
            fields=[
                "name", "booking_date",
                "start_time", "duration_hours"
            ]
        )

        for booking in bookings:
            if self.has_time_overlap(booking):
                frappe.throw(
                    f"Vehicle is already reserved in booking {booking.name}."
                )

    def check_driver_conflict(self):
        if not self.driver or self.status not in ACTIVE_STATUSES:
            return

        bookings = frappe.get_all(
            "Booking",
            filters={
                "driver": self.driver,
                "status": ["in", ACTIVE_STATUSES],
                "name": ["!=", self.name or ""]
            },
            fields=[
                "name", "booking_date",
                "start_time", "duration_hours"
            ]
        )

        for booking in bookings:
            if self.has_time_overlap(booking):
                frappe.throw(
                    f"Driver is already assigned to booking {booking.name}."
                )

    def on_update(self):
        self.sync_vehicle_status(self.vehicle)

        old_doc = self.get_doc_before_save()
        if old_doc and old_doc.vehicle != self.vehicle:
            self.sync_vehicle_status(old_doc.vehicle)

    def on_trash(self):
        self.sync_vehicle_status(self.vehicle, exclude_current=True)

    def sync_vehicle_status(self, vehicle, exclude_current=False):
        if not vehicle:
            return

        current_status = frappe.db.get_value(
            "Vehicle", vehicle, "status"
        )

        if not current_status or current_status == "In Service":
            return

        filters = {
            "vehicle": vehicle,
            "status": ["in", ACTIVE_STATUSES]
        }

        if exclude_current and self.name:
            filters["name"] = ["!=", self.name]

        active_booking_exists = frappe.db.exists(
            "Booking", filters
        )

        new_status = "Booked" if active_booking_exists else "Available"

        frappe.db.set_value(
            "Vehicle",
            vehicle,
            "status",
            new_status,
            update_modified=False
        )
