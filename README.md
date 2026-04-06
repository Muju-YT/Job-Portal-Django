# Django Full-Stack Job Portal

A complete, modern Job Portal Web Application built using Python, Django, HTML5, CSS3, JavaScript, and Bootstrap 5. 

## Key Features

1. **Role-Based Workflows:**
   * **Job Seeker (Candidate):** Can register, update a profile, upload a resume/profile picture, search/filter for jobs, apply to jobs with one click, and track application statuses (Pending, Shortlisted, Accepted, Rejected) in their Candidate Dashboard.
   * **Employer (Recruiter):** Can register, set up their Company Profile (logo, description, location), post new opportunities, manage existing jobs, view all applicants for a job, download resumes, and instantly update applicant statuses.
   * **Admin:** Uses Django’s built-in robust Admin interface to monitor and manage Users, Profiles, Companies, Jobs, and Applications.

2. **Sleek UI/UX Design:**
   * Customized with Bootstrap 5.
   * Responsive layout across Mobile, Tablet, and Desktop.
   * Includes modern touches: hover animations, shadow effects, and card-based layouts.

## Requirements
* Python 3.9+
* Django 4.0+ (Tested on Django 5)
* Pillow (to manage image/resume file uploads)

## Setup and Installation

1. **Create and Activate a Virtual Environment:**
   Run the following command in your terminal/command prompt:
   ```bash
   python -m venv venv
   ```
   * Windows: `venv\Scripts\activate`
   * Mac/Linux: `source venv/bin/activate`

2. **Install Dependencies:**
   ```bash
   pip install django pillow
   ```

3. **Apply Database Migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a Superuser (for the Admin Panel):**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to configure an admin email and password.

5. **Run the Development Server:**
   ```bash
   python manage.py runserver
   ```
   Open your browser and navigate to `http://127.0.0.1:8000/`.

## Application Structure

- **`accounts/`**: Manages custom User model with Role flags (`is_employer`, `is_job_seeker`). Handles profile creation for job seekers and authentication logic.
- **`companies/`**: Handles the `Company` profile, the Employer Dashboard, job postings, and managing job applications.
- **`jobs/`**: Hosts the `Job` model, general job listing/searching logic, and the home page.
- **`applications/`**: Contains the `Application` logic linking Users to Jobs, along with status tracking.
