from django.shortcuts import render

def take_quiz(request, quiz_id):
    return render(request, 'quizzes/take_quiz.html')

def submit_quiz(request, quiz_id):
    return render(request, 'quizzes/results.html')

def quiz_results(request, attempt_id):
    return render(request, 'quizzes/results.html')