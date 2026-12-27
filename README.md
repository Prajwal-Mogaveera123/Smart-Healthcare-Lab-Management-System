
# Smart Healthcare Laboratory Management System

## Project Overview
The Smart Healthcare Laboratory Management System is a web-based application developed using Python, Django and MySQL.

It helps healthcare laboratories manage patient registration, laboratory tests, test assignments, test results, patient reports, billing and payment records through a centralized dashboard.

## Technologies Used
- Python
- Django Framework
- MySQL
- HTML
- CSS
- JavaScript
- VS Code

## Main Features

### 1. Patient Management
- Register new patients
- View patient details
- Search patients
- Update patient information
- Delete patient records

### 2. Laboratory Test Management
- Add laboratory tests
- View available tests
- Search tests
- Edit and delete tests

### 3. Test Assignment Management
- Assign tests to patients
- Track test status
- Update assignment status
- View patient test history

### 4. Laboratory Result Management
- Enter laboratory test results
- Store reference ranges
- Add remarks
- Generate patient laboratory reports

### 5. Billing and Payment Management
- Generate patient bills
- View billing records
- Track pending payments
- Update payment status
- Calculate total revenue

### 6. Central Dashboard
- Total patients
- Total laboratory tests
- Total assignments
- Completed and pending assignments
- Total bills
- Total revenue
- Pending payments

## Project Structure

Smart_Healthcare_Lab/
- config/
- core/
- patients/
- labtests/
- manage.py
- README.md

## Installation and Execution

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install project dependencies.
4. Configure the MySQL database.
5. Run database migrations.
6. Start the Django development server.

## Run the Project

```bash
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Future Enhancements
- User role-based authentication
- Email notifications
- PDF report downloads
- Online payment integration
- Advanced analytics
