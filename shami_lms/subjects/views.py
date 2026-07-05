from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Subject, Unit, Topic


def home(request):
    """Homepage view"""
    subjects = Subject.objects.filter(is_active=True).order_by('order', 'name')[:4]
    return render(request, 'subjects/home.html', {'subjects': subjects})


def subject_list(request):
    """Display all active subjects"""
    level = request.GET.get('level', '')
    subjects = Subject.objects.filter(is_active=True).order_by('order', 'name')
    if level:
        subjects = subjects.filter(level=level)
    return render(request, 'subjects/subject_list.html', {
        'subjects': subjects,
        'selected_level': level,
    })


def subject_detail(request, slug):
    """Display subject details with its units"""
    subject = get_object_or_404(Subject, slug=slug, is_active=True)
    units = subject.units.filter(is_active=True).order_by('order', 'title')
    return render(request, 'subjects/subject_detail.html', {
        'subject': subject,
        'units': units,
    })


def unit_detail(request, subject_slug, unit_slug):
    """Display unit details with topics and quizzes"""
    subject = get_object_or_404(Subject, slug=subject_slug, is_active=True)
    unit = get_object_or_404(Unit, subject=subject, slug=unit_slug, is_active=True)
    topics = unit.topics.filter(is_active=True).order_by('order', 'title')
    quizzes = unit.quizzes.filter(is_active=True)
    return render(request, 'subjects/unit_detail.html', {
        'subject': subject,
        'unit': unit,
        'topics': topics,
        'quizzes': quizzes,
    })