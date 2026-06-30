from django.db import models

class GratitudeEntry(models.Model):
    MOOD_CHOICES = [
        ('great', '😄 Great'),
        ('good', '🙂 Good'),
        ('neutral', '🎈 Neutral'),
        ('tired', '🥱 Tired'),
        ('hard', '💔 Hard day'),
    ]

    content = models.TextField()
    mood = models.CharField(max_length=10, choices=MOOD_CHOICES, default='good')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.created_at.strftime('%d/%m/%Y')} - {self.mood}"
    
    class Meta:
        ordering = ['-created_at']