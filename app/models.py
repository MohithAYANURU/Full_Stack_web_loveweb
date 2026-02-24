from django.db import models

# Create your models here.
class Memory(models.Model):
    CATEGORY_CHOICES = [
                ('CUTE','Cute/Romantic'),
                ('GOOFY','Goofy/Funny'),
    ]
    title = models.CharField(max_length=200)
    media_field = models.FileField(upload_to='memories/')
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES , default='CUTE')
    caption  = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} ({self.category})'