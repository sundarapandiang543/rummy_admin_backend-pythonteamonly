from django.db import models

class User(models.Model):
    user_id = models.CharField(max_length=20, unique=True)
    username = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15, unique=True)
    email = models.EmailField(blank=True, null=True)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.user_id:
            last_user = User.objects.order_by('-id').first()
            next_id = 1 if not last_user else last_user.id + 1
            self.user_id = f"USR{next_id:06d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user_id} - {self.username}"
