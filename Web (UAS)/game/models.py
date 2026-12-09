from django.db import models

class GameHistory(models.Model):
    CHOICES = [
        ('Gunting', 'Gunting'),
        ('Batu', 'Batu'),
        ('Kertas', 'Kertas'),
    ]
    RESULT_CHOICES = [
        ('MENANG', 'MENANG'),
        ('KALAH', 'KALAH'),
        ('SERI', 'SERI'),
    ]
    
    player_choice = models.CharField(max_length=10, choices=CHOICES)
    computer_choice = models.CharField(max_length=10, choices=CHOICES)
    result = models.CharField(max_length=10, choices=RESULT_CHOICES)
    played_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player_choice} vs {self.computer_choice} -> {self.result}"