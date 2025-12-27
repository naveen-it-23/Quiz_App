from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Quiz, Question, Result
from django.contrib import messages
from django.contrib.auth import login


def home(request):
    quizzes = Quiz.objects.all()
    return render(request, 'quiz/home.html', {'quizzes': quizzes})


@login_required
def quiz_view(request, quiz_id):
    quiz = Quiz.objects.get(id=quiz_id)
    questions = Question.objects.filter(quiz=quiz)

    if request.method == 'POST':
        score = 0
        for q in questions:
            ans = request.POST.get(str(q.id))
            if ans and int(ans) == q.correct_option:
                score += 1

        Result.objects.create(user=request.user, quiz=quiz, score=score)
        return redirect('result', quiz_id=quiz.id)

    return render(request, 'quiz/quiz.html', {
        'quiz': quiz,
        'questions': questions
    })


@login_required
def result(request, quiz_id):
    quiz = Quiz.objects.get(id=quiz_id)
    result = Result.objects.filter(user=request.user, quiz=quiz).last()
    return render(request, 'quiz/result.html', {'result': result})


def leaderboard(request):
    results = Result.objects.order_by('-score')
    return render(request, 'quiz/leaderboard.html', {'results': results})


def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')
        messages.error(request, 'Invalid credentials')

    return render(request, 'quiz/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


def register(request):
    if request.method == 'POST':
        if request.POST['password1'] != request.POST['password2']:
            messages.error(request, 'Passwords do not match')
            return redirect('register')

        if User.objects.filter(username=request.POST['username']).exists():
            messages.error(request, 'Username already exists')
            return redirect('register')

        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password1']
        )
        login(request, user)
        return redirect('home')

    return render(request, 'quiz/register.html')
def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # 1️⃣ Password check
        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        # 2️⃣ Username already exists check (THIS FIXES YOUR ERROR)
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Choose another.")
            return redirect('register')

        # 3️⃣ Create user safely
        user = User.objects.create_user(
            username=username,
            password=password1
        )

        login(request, user)
        return redirect('home')

    return render(request, 'quiz/register.html')