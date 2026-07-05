from django.db import models
from django.contrib.auth import get_user_model
from subjects.models import Subject

User = get_user_model()


class StudentProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='progress')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    units_completed = models.IntegerField(default=0)
    total_units = models.IntegerField(default=0)
    average_score = models.FloatField(default=0)
    last_activity = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['user', 'subject']
        verbose_name_plural = 'Student Progress'
    
    def __str__(self):
        return f"{self.user.username} - {self.subject.name}"


class Certificate(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='certificates')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    certificate_number = models.CharField(max_length=50, unique=True)
    score = models.FloatField()
    grade = models.CharField(max_length=5)
    issue_date = models.DateField(auto_now_add=True)
    pdf_file = models.FileField(upload_to='certificates/', null=True, blank=True)
    
    class Meta:
        ordering = ['-issue_date']
    
    def __str__(self):
        return f"{self.user.username} - {self.subject.name} Certificate"
    
    def save(self, *args, **kwargs):
        if not self.certificate_number:
            import uuid
            self.certificate_number = f"SHAMI-{str(uuid.uuid4()).upper()[:8]}"
        super().save(*args, **kwargs)