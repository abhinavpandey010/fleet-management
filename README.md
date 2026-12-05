# Fleet Management System

A custom Fleet Management application developed using the **Frappe Framework** to manage drivers, vehicles, customers and vehicle bookings.

The system helps manage vehicle availability, booking operations, fare calculation, business validations and user permissions.

## 1. Features

- **Driver Management:** Create, view and manage driver records.
- **Vehicle Management:** Maintain vehicle information and availability.
- **Customer Management:** Store and manage customer details.
- **Booking Management:** Create and manage vehicle bookings.
- **Automatic Fare Calculation:** Calculate total booking amount using duration and hourly rate.
- **Booking Conflict Prevention:** Prevent overlapping bookings for the same vehicle or driver.
- **Vehicle Status Synchronization:** Automatically update vehicle status based on active bookings.
- **Data Validation:** Prevent duplicate license numbers, duplicate vehicle registration numbers and invalid records.
- **Driver Availability:** Disabled drivers are excluded from booking selection.
- **Role-Based Access Control:** Different permissions for Fleet Manager and Fleet Staff.
- **REST API Integration:** Retrieve fleet records and create bookings through custom API endpoints.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Frappe Framework | Application framework |
| Python | Backend development and business logic |
| JavaScript | Client-side functionality |
| MariaDB | Database management |
| HTML | Structure of web pages |
| CSS | Styling |
| Postman | API testing |
| Git and GitHub | Version control and code hosting |

## 3. Application DocTypes

The application contains four main DocTypes.

| DocType | Description |
|---|---|
| Driver | Stores driver details, phone number and license information |
| Vehicle | Stores vehicle make, model, year, registration number and status |
| Customer | Stores customer name, phone number, email and address |
| Booking | Manages customer bookings, vehicles, drivers, dates and payment calculations |

### DocType Relationships

- Booking is linked to Customer.
- Booking is linked to Vehicle.
- Booking can be assigned to a Driver.

## 4. Business Logic

The application implements the following business rules:

1. Automatically calculates the total booking amount using:

   **Total Amount = Duration Hours × Hourly Rate**

2. Prevents overlapping bookings for the same vehicle.
3. Prevents a driver from being assigned to overlapping bookings.
4. Prevents booking of vehicles marked as In Service.
5. Prevents assignment of disabled drivers.
6. Automatically changes vehicle status to Booked when it has an active booking.
7. Changes vehicle status to Available when no active booking remains.
8. Prevents duplicate driver license numbers.
9. Prevents duplicate vehicle license plates.
10. Validates customer phone numbers and other required fields.

## 5. User Roles and Permissions

The application has two custom roles.

### Fleet Manager

- View, create, edit and delete Driver records.
- View, create, edit and delete Vehicle records.
- View, create, edit and delete Customer records.
- View, create, edit and delete Booking records.

### Fleet Staff

- View Driver records.
- View Vehicle records.
- View, create and edit Customer records.
- View, create and edit Booking records.
- Cannot delete Customer or Booking records.
- Cannot create or edit Driver and Vehicle records.

## 6. Installation and Setup

### Prerequisites

- Python
- Frappe Bench
- MariaDB
- Redis
- Node.js
- Yarn

### Step 1: Get the application

From your Frappe Bench directory, run:

```bash
bench get-app --branch version-16 https://github.com/abhinavpandey010/fleet-management.git
```

### Step 2: Install the application

```bash
bench --site fleet.local install-app fleet_management
```

### Step 3: Run database migrations

```bash
bench --site fleet.local migrate
```

### Step 4: Start the development server

```bash
bench start
```

### Step 5: Open the application

```text
http://localhost:8000/app
```

Log in using your Frappe user credentials.

## 7. REST API Documentation

The application provides six custom API endpoints.

### Base URL

```text
http://127.0.0.1:8000
```

### Authentication

The APIs use Frappe API Key and API Secret authentication.

In Postman:

1. Open the Authorization tab.
2. Select Basic Auth.
3. Enter your API Key as Username.
4. Enter your API Secret as Password.

Alternatively, use the following HTTP header:

```text
Authorization: token API_KEY:API_SECRET
```

Replace the placeholders with your actual credentials. Never publish API credentials.

### API Endpoints Overview

| No. | Method | Endpoint | Description |
|---|---|---|---|
| 1 | GET | `get_available_vehicles` | Returns available vehicles |
| 2 | GET | `get_all_drivers` | Returns enabled drivers |
| 3 | GET | `get_all_customers` | Returns customer records |
| 4 | GET | `get_all_bookings` | Returns booking records |
| 5 | GET | `get_booking_details` | Returns details of a specific booking |
| 6 | POST | `create_booking` | Creates a new booking |

All endpoints use this URL prefix:

```text
/api/method/fleet_management.api.
```

### 7.1 Get Available Vehicles

**Method:** GET

```text
/api/method/fleet_management.api.get_available_vehicles
```

Returns vehicles whose status is Available.

### 7.2 Get All Drivers

**Method:** GET

```text
/api/method/fleet_management.api.get_all_drivers
```

Returns drivers whose Enabled field is set to 1.

### 7.3 Get All Customers

**Method:** GET

```text
/api/method/fleet_management.api.get_all_customers
```

Returns customer records with their names, phone numbers, email addresses and addresses.

### 7.4 Get All Bookings

**Method:** GET

```text
/api/method/fleet_management.api.get_all_bookings
```

Returns all bookings accessible to the requesting user.

An optional customer parameter can filter bookings.

Example:

```text
/api/method/fleet_management.api.get_all_bookings?customer=CUS-00001
```

**Parameter:**

| Parameter | Description |
|---|---|
| customer | Customer document ID |

### 7.5 Get Booking Details

**Method:** GET

```text
/api/method/fleet_management.api.get_booking_details?booking_id=BK-00001
```

**Required parameter:**

| Parameter | Example |
|---|---|
| booking_id | BK-00001 |

Returns the details of a particular booking, including customer, vehicle, driver, pickup point, date, time, duration, hourly rate and total amount.

### 7.6 Create Booking

**Method:** POST

```text
/api/method/fleet_management.api.create_booking
```

**Request Body:** Select Body → raw → JSON in Postman.

Example:

```json
{
    "customer": "CUS-00001",
    "vehicle": "1",
    "pickup_point": "Noida Sector 128",
    "booking_date": "2026-12-10",
    "start_time": "10:00:00",
    "duration_hours": 5,
    "hourly_rate": 2000,
    "driver": null
}
```

Use existing Customer and Vehicle document IDs. The selected vehicle must be available, and the booking must not conflict with another active booking.

**Example successful response:**

```json
{
    "message": {
        "message": "Booking created successfully.",
        "booking_id": "BK-00002",
        "total_amount": 10000,
        "status": "Requested"
    }
}
```

The booking ID is generated automatically by Frappe.

## 8. API Testing with Postman

All six custom API endpoints are tested using Postman.

The API test screenshots are stored in:

```text
screenshots/api-tests/
```

### API Test Screenshots

**1. Get Available Vehicles**

![Get Available Vehicles](screenshots/api-tests/01-available-vehicles.png)

**2. Get All Drivers**

![Get All Drivers](screenshots/api-tests/02-all-drivers.png)

**3. Get All Customers**

![Get All Customers](screenshots/api-tests/03-all-customers.png)

**4. Get All Bookings**

![Get All Bookings](screenshots/api-tests/04-all-bookings.png)

**5. Get Booking Details**

![Get Booking Details](screenshots/api-tests/05-booking-details.png)

**6. Create Booking**

![Create Booking](screenshots/api-tests/06-create-booking.png)

## 9. Application Screenshots

Application demonstration screenshots are stored in:

```text
screenshots/demo-screenshots/
```

### 9.1 Frappe Desk and Dashboard

![Frappe Desk](screenshots/demo-screenshots/01-dashboard/01-frappe-desk.png)

### 9.2 Driver Management

**Driver List**

![Driver List](screenshots/demo-screenshots/02-drivers/01-driver-list.png)

**Driver Details**

![Driver Details](screenshots/demo-screenshots/02-drivers/02-driver-details.png)

**Driver Creation Form**

![Driver Creation Form](screenshots/demo-screenshots/02-drivers/03-driver-creation-form.png)

### 9.3 Vehicle Management

**Vehicle List**

![Vehicle List](screenshots/demo-screenshots/03-vehicles/01-vehicle-list.png)

**Vehicle Details**

![Vehicle Details](screenshots/demo-screenshots/03-vehicles/02-vehicle-details.png)

**Vehicle Available Status**

![Vehicle Available Status](screenshots/demo-screenshots/03-vehicles/03-vehicle-available-status.png)

**Vehicle Status Options**

![Vehicle Status Options](screenshots/demo-screenshots/03-vehicles/04-vehicle-status-options.png)

### 9.4 Customer Management

**Customer List**

![Customer List](screenshots/demo-screenshots/04-customers/01-customer-list.png)

**Customer Details**

![Customer Details](screenshots/demo-screenshots/04-customers/02-customer-details.png)

**Customer Creation Form**

![Customer Creation Form](screenshots/demo-screenshots/04-customers/03-customer-creation-form.png)

### 9.5 Booking Management

**Booking List**

![Booking List](screenshots/demo-screenshots/05-bookings/01-booking-list.png)

**Booking Details**

![Booking Details](screenshots/demo-screenshots/05-bookings/02-booking-details.png)

**Automatic Total Calculation**

![Automatic Total Calculation](screenshots/demo-screenshots/05-bookings/03-booking-total-calculation.png)

**Booking Creation Form**

![Booking Creation Form](screenshots/demo-screenshots/05-bookings/04-booking-creation-form.png)

### 9.6 Booking Workflow

**Confirmed Booking**

![Confirmed Booking](screenshots/demo-screenshots/06-booking-workflow/01-confirmed-booking.png)

**Vehicle Booked Status**

![Vehicle Booked Status](screenshots/demo-screenshots/06-booking-workflow/02-vehicle-booked.png)

**Completed Booking**

![Completed Booking](screenshots/demo-screenshots/06-booking-workflow/03-completed-booking.png)

**Vehicle Available After Completion**

![Vehicle Available After Completion](screenshots/demo-screenshots/06-booking-workflow/04-vehicle-available-after-completion.png)

### 9.7 Data Validation

**Duplicate License Validation**

![Duplicate License Validation](screenshots/demo-screenshots/07-validations/01-duplicate-license-error.png)

**Duplicate Vehicle Plate Validation**

![Duplicate Plate Validation](screenshots/demo-screenshots/07-validations/02-duplicate-plate-error.png)

**Invalid Vehicle Year**

![Invalid Vehicle Year](screenshots/demo-screenshots/07-validations/03-invalid-year-error.png)

**Invalid Phone Number**

![Invalid Phone Number](screenshots/demo-screenshots/07-validations/04-invalid-phone-error.png)

**Zero Duration Validation**

![Zero Duration](screenshots/demo-screenshots/07-validations/05-zero-duration-error.png)

**Negative Hourly Rate Validation**

![Negative Hourly Rate](screenshots/demo-screenshots/07-validations/06-negative-rate-error.png)

**Vehicle Booking Conflict**

![Vehicle Booking Conflict](screenshots/demo-screenshots/07-validations/07-vehicle-conflict-error.png)

**Disabled Driver Not Available for Booking**

![Disabled Driver Not Available](screenshots/demo-screenshots/07-validations/08-driver-not-available-in-booking.png)

### 9.8 Role-Based Permissions

**Fleet Manager Access**

![Fleet Manager Access](screenshots/demo-screenshots/08-permissions/01-fleet-manager-access.png)

**Fleet Staff Vehicle Restriction**

![Fleet Staff Vehicle Restriction](screenshots/demo-screenshots/08-permissions/02-fleet-staff-vehicle-restriction.png)

**Fleet Staff Customer Access**

![Fleet Staff Customer Access](screenshots/demo-screenshots/08-permissions/03-fleet-staff-customer-access.png)

**Fleet Staff Booking Access**

![Fleet Staff Booking Access](screenshots/demo-screenshots/08-permissions/04-fleet-staff-booking-access.png)

## 10. GitHub Repository

**Project Repository:**

https://github.com/abhinavpandey010/fleet-management

## 11. Project Objective

The objective of this project is to develop a functional Fleet Management application using the Frappe Framework and understand its core development concepts, including:

- Custom DocTypes and relationships
- Python controllers and business logic
- Frappe ORM
- Client-side JavaScript
- Role-based permissions
- REST API development and testing
- Git and GitHub integration

---

**Developed as a Frappe Framework Developer Onboarding Project.**