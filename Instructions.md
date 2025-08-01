Setup Instructions:
1. Create virtual environment and install Django: pip install django
2. Navigate to project directory and ensure this structure exists.
3. Run `python manage.py makemigrations` and `python manage.py migrate`.
4. Create superuser: `python manage.py createsuperuser`.
5. Run server: `python manage.py runserver`.
6. Visit /register/ to create account with custom RGB pattern and image sequence.
7. Login flows: /login/ then /second-factor/ for full access.
Note: SECRET_KEY in settings.py must be replaced with a secure random value before production.
