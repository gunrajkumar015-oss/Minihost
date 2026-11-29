from django.db import models
import uuid
from django.contrib.auth.models import User

def get_upload_path(instance,filename):
    return f"user_sites/{instance.unique_id}/{filename}"

class UserWebsite(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE, null=True, blank=True)
    unique_id=models.CharField(max_length=10,unique=True,default=uuid.uuid4().hex[:10])
    site_name=models.CharField(max_length=100, null=True, blank=True)     
    html_file=models.FileField(upload_to=get_upload_path,null=True,blank=True)
    css_file=models.FileField(upload_to=get_upload_path,null=True,blank=True)
    js_file=models.FileField(upload_to=get_upload_path,null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.site_name}({self.unique_id})"
    
class supportTicket(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)
    email=models.EmailField()
    subject=models.CharField(max_length=200)
    messsage=models.TextField()
    is_resolved=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

   
# Create your models here.