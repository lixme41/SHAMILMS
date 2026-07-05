from django.shortcuts import render

def student_progress(request):
    return render(request, 'reports/progress.html')

def view_certificate(request, certificate_id):
    return render(request, 'reports/certificate.html')

def download_certificate(request, certificate_id):
    return render(request, 'reports/certificate.html')