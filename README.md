# Complaint Management System

## Overview

The Complaint Management System is a Django-based web application designed to streamline the process of managing complaints. It provides functionality for users to submit complaints, track their status, and for administrators to review and resolve complaints.

## Features

- **User Registration and Authentication**: Users can register, log in, and manage their profiles.
- **Complaint Submission**: Users can create complaints with a title and description.
- **Complaint Tracking**: Users can view the status of their complaints.
- **Admin Dashboard**: Administrators can view all complaints, update their status, and provide feedback.
- **Role-Based Access Control**: Different functionalities for users and administrators.

## Technologies Used

- **Backend**: Django 5.2.9
- **Frontend**: HTML, CSS (Bootstrap-inspired custom styles)
- **Database**: SQLite (default Django database)

## Installation

1. **Clone the Repository**:

   ```bash
   git clone complaint_management_django.git
   cd complaint_management_django
   ```

2. **Set Up a Virtual Environment**:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

4. **Apply Migrations**:

   ```bash
   python manage.py migrate
   ```

5. **Run the Development Server**:

   ```bash
   python manage.py runserver
   ```

6. **Access the Application**:
   Open your browser and navigate to `http://127.0.0.1:8000/`.

## Usage

### For Users:

1. Register for an account.
2. Log in to the system.
3. Submit complaints and track their status.

### For Administrators:

1. Log in with admin credentials.
2. Access the admin dashboard to view and manage complaints.

## Project Structure

- `accounts/`: Handles user authentication and profile management.
- `complaints/`: Manages complaint-related functionality.
- `dashboard/`: Provides the admin dashboard for complaint management.
- `templates/`: Contains HTML templates for the application.
- `static/`: (if added) Contains static files like CSS and JavaScript.

## Contributing

1. Fork the repository.
2. Create a new branch for your feature or bug fix.
3. Commit your changes and push to your fork.
4. Submit a pull request.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Acknowledgments

- Django Documentation: https://docs.djangoproject.com/
- Bootstrap for design inspiration.
