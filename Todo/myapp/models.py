from django.db import models

# Create your models here.
class todo(models.Model):
    taskname=models.CharField(max_length=100)
    duedate=models.DateField()
    PRIORITY_CHOICES=[
        ('high','High'),
        ('medium','Medium'),
        ('low','Low')
        
    ]
    priority= models.CharField(max_length=10,choices=PRIORITY_CHOICES,default='medium')
    status = models.CharField(
        max_length=20,
        choices=[('Pending', 'Pending'), ('Completed', 'Completed')],
        default='Pending'
    )
    def __str__(self):
        return f"{self.duedate} - {self.taskname} - {self.priority} - {self.status}"


