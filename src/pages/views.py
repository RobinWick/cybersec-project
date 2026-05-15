from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db import connection

from .models import Note


# ---------------------------------------------------------------------------
# Auth views
# ---------------------------------------------------------------------------

def loginView(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        return render(request, 'pages/login.html', {'error': 'Invalid credentials'})
    return render(request, 'pages/login.html')


def registerView(request):
    if request.method == 'POST':
        username = request.POST.get('username', '')
        password = request.POST.get('password', '')

        if User.objects.filter(username=username).exists():
            return render(request, 'pages/register.html', {'error': 'Username already taken'})

        # FLAW 5 (A2:2017 - Broken Authentication):
        # The password is assigned directly to the user object without hashing.
        # Django's User model stores it as plain text when you set .password directly.
        # A database dump or SQL injection attack reveals all passwords in clear text.
        user = User(username=username)
        user.password = password  # plain text -- never do this in real code
        user.save()

        # FIX: Use create_user() which runs the password through PBKDF2-SHA256 with a salt.
        # user = User.objects.create_user(username=username, password=password)

        return redirect('/login/')
    return render(request, 'pages/register.html')


def logoutView(request):
    logout(request)
    return redirect('/login/')


# ---------------------------------------------------------------------------
# Notes views
# ---------------------------------------------------------------------------

@login_required
def homeView(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'pages/home.html', {'notes': notes})


@login_required
def noteDetailView(request, note_id):
    # FLAW 2 (A5:2017 - Broken Access Control):
    # The note is fetched by primary key only. There is no check that request.user
    # is the owner. Any authenticated user can view any other user's note by
    # changing the ID in the URL (e.g. /notes/1/, /notes/2/, ...).
    try:
        note = Note.objects.get(id=note_id)
    except Note.DoesNotExist:
        return redirect('/')

    # FIX: Filter by both id and owner so only the owner can read the note.
    # try:
    #     note = Note.objects.get(id=note_id, owner=request.user)
    # except Note.DoesNotExist:
    #     return redirect('/')

    return render(request, 'pages/note_detail.html', {'note': note})


@login_required
def createNoteView(request):
    if request.method == 'POST':
        title = request.POST.get('title', '')
        content = request.POST.get('content', '')
        Note.objects.create(title=title, content=content, owner=request.user)
        return redirect('/')
    return render(request, 'pages/create_note.html')


@login_required
def searchView(request):
    query = request.GET.get('q', '')
    results = []

    if query:
        # FLAW 1 (A1:2017 - Injection / SQL Injection):
        # The user-supplied query string is directly concatenated into a raw SQL statement.
        # An attacker can break out of the LIKE clause and run arbitrary SQL.
        #
        # Proof-of-concept payload to dump all usernames and passwords:
        #   ' UNION SELECT id, username, password FROM auth_user --
        #
        # This returns rows from the auth_user table, leaking every account's credentials.
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, content FROM pages_note WHERE title LIKE '%" + query + "%'"
            )
            rows = cursor.fetchall()
            results = [{'id': r[0], 'title': r[1], 'content': r[2]} for r in rows]

        # FIX: Use a parameterized query. The database driver escapes all special characters
        # in the placeholder value, making injection impossible.
        # with connection.cursor() as cursor:
        #     cursor.execute(
        #         "SELECT id, title, content FROM pages_note WHERE title LIKE %s",
        #         ['%' + query + '%']
        #     )
        #     rows = cursor.fetchall()
        #     results = [{'id': r[0], 'title': r[1], 'content': r[2]} for r in rows]

    return render(request, 'pages/search.html', {'results': results, 'query': query})
