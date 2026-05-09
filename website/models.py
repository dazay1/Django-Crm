from django.db import models

# Create your models here.
# here this created_at,  first_name and others are column names
class Record(models.Model):
  created_at = models.DateTimeField(auto_now_add=True)
  first_name = models.CharField(max_length=50)
  last_name = models.CharField(max_length=50)
  email = models.CharField(max_length=100)
  phone = models.CharField(max_length=15)
  address = models.CharField(max_length=100)
  city = models.CharField(max_length=50)
  state = models.CharField(max_length=50)
  zipcode = models.CharField(max_length=20)
  
  # Because of this code here in html it will only show the firstName and lastName of the user
  def __str__(self):
    return(f"{self.first_name} {self.last_name}")