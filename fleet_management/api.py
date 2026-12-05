
import frappe
from frappe.utils import flt


@frappe.whitelist()
def get_available_vehicles():
    """Return all vehicles currently available for booking."""

    vehicles = frappe.get_list(
        "Vehicle",
        filters={"status": "Available"},
        fields=[
            "name",
            "make",
            "model",
            "year",
            "license_plate",
            "color",
            "status"
        ],
        order_by="make asc"
    )

    return vehicles


@frappe.whitelist()
def get_all_drivers():
    """Return enabled drivers."""

    return frappe.get_list(
        "Driver",
        filters={"enabled": 1},
        fields=[
            "name",
            "first_name",
            "last_name",
            "phone_number",
            "license_number"
        ],
        order_by="first_name asc"
    )


@frappe.whitelist()
def get_all_customers():
    """Return customer records."""

    return frappe.get_list(
        "Customer",
        fields=[
            "name",
            "customer_name",
            "phone_number",
            "email",
            "address"
        ],
        order_by="customer_name asc"
    )


@frappe.whitelist()
def get_all_bookings(customer=None):
    """Return all bookings or bookings of a specific customer."""

    filters = {}

    if customer:
        filters["customer"] = customer

    return frappe.get_list(
        "Booking",
        filters=filters,
        fields=[
            "name",
            "customer",
            "vehicle",
            "driver",
            "booking_date",
            "start_time",
            "duration_hours",
            "hourly_rate",
            "total_amount",
            "status"
        ],
        order_by="creation desc"
    )


@frappe.whitelist()
def get_booking_details(booking_id):
    """Return details of one booking."""

    if not frappe.db.exists("Booking", booking_id):
        frappe.throw("Booking does not exist.")

    booking = frappe.get_doc("Booking", booking_id)

    return {
        "name": booking.name,
        "customer": booking.customer,
        "vehicle": booking.vehicle,
        "driver": booking.driver,
        "pickup_point": booking.pickup_point,
        "booking_date": booking.booking_date,
        "start_time": booking.start_time,
        "duration_hours": booking.duration_hours,
        "hourly_rate": booking.hourly_rate,
        "total_amount": booking.total_amount,
        "status": booking.status
    }


@frappe.whitelist()
def create_booking(
    customer,
    vehicle,
    pickup_point,
    booking_date,
    start_time,
    duration_hours,
    hourly_rate,
    driver=None
):
    """Create a booking using the Booking controller validations."""

    booking = frappe.get_doc({
        "doctype": "Booking",
        "customer": customer,
        "vehicle": vehicle,
        "driver": driver,
        "pickup_point": pickup_point,
        "booking_date": booking_date,
        "start_time": start_time,
        "duration_hours": flt(duration_hours),
        "hourly_rate": flt(hourly_rate),
        "status": "Requested"
    })

    booking.insert()

    return {
        "message": "Booking created successfully.",
        "booking_id": booking.name,
        "total_amount": booking.total_amount,
        "status": booking.status
    }
