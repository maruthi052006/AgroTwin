# AgroTwin AI

A full-stack AI-Driven Digital Twin Platform for Climate-Based Crop Yield Prediction and Smart Irrigation Management using Django framework with a futuristic dark-themed UI design and complete multi-role authentication system.

## Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd "AGRO TWIN"
   ```

2. **Set up Virtual Environment:**
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Update the `.env` file with your `GOOGLE_API_KEY`, `OPENWEATHER_API_KEY`, database credentials, and email credentials.

5. **Database Setup:**
   Make sure PostgreSQL is running.
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py populate_demo  # Optional: to populate demo data
   ```

6. **Run Server:**
   ```bash
   python manage.py runserver
   ```

## Roles & Authentication
- **Admin**: Full access.
- **Agricultural Officer**: District-level overview and management.
- **Farmer**: Individual farm dashboard and twin simulation.

# AgroTwin