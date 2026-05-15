# SecureNotes - Cyber Security Base 2025 Project

A deliberately vulnerable Django notes application demonstrating five OWASP Top 10 (2017) security flaws.

## Setup

```bash
cd src
pip install -r ../requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000

## Create test users

```bash
python manage.py shell
```
```python
from django.contrib.auth.models import User
# Normal user (created via /register/ -- password stored as plain text, demonstrating Flaw 5)
# Admin user for Django admin panel
User.objects.create_superuser('admin', '', 'admin123')
```

Or just register two accounts via the web UI at /register/.

## Demonstrating the flaws

### Flaw 1 - SQL Injection (/search/)
Log in, go to Search, enter:
```
' UNION SELECT id, username, password FROM auth_user --
```
You will see rows from the auth_user table in the results, leaking all usernames and stored passwords.

### Flaw 2 - Broken Access Control (/notes/<id>/)
Log in as user A, create a note. Note the ID in the URL.
Log in as user B, manually navigate to /notes/1/ -- you can read user A's private note.

### Flaw 3 - XSS (/notes/create/)
Create a note with this content:
```
<img src=x onerror="alert('XSS: cookie=' + document.cookie)">
```
Open the note. The script executes in the browser. In a real attack this would steal session cookies.

### Flaw 4 - Security Misconfiguration (settings.py)
With DEBUG=True, trigger any 404 or 500 error. Django shows a full debug page revealing
installed apps, middleware, environment, and local variable values. The hardcoded SECRET_KEY
is visible in the public repo, allowing session cookie forgery.

### Flaw 5 - Broken Authentication (/register/)
Register an account, then check the database:
```bash
python manage.py dbshell
SELECT username, password FROM auth_user;
```
Passwords appear in plain text instead of being hashed.

## Screenshots

Place screenshots in the `screenshots/` folder named:
- flaw-1-before-1.png, flaw-1-after-1.png
- flaw-2-before-1.png, flaw-2-after-1.png
- flaw-3-before-1.png, flaw-3-after-1.png
- flaw-4-before-1.png, flaw-4-after-1.png
- flaw-5-before-1.png, flaw-5-after-1.png
