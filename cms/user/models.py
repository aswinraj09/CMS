from django.db import models

class user_tbl(models.Model):
    user_name = models.CharField(max_length=20)
    user_email = models.EmailField()
    user_number = models.CharField()
    user_password = models.CharField()
    user_confirm_password = models.CharField()