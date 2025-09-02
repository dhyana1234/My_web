from django.db import models

# Create your models here.

class AdminUserMaster(models.Model):
    Adm_Name = models.CharField(max_length=200)
    Adm_Email = models.EmailField()
    Adm_Contact = models.IntegerField()
    Adm_Password = models.CharField()
    Adm_Role = models.CharField()
    Adm_Status = models.BooleanField()

class CategoryMaster(models.Model):
    CtmName = models.CharField(max_length=500)
    CtmSlug = models.CharField()
    CtmStatus = models.BooleanField()
    CtmSeqno = models.IntegerField()

class Article_Master(models.Model):
    artName = models.CharField(max_length=200)
    artCat = models.ForeignKey(CategoryMaster,on_delete=models.CASCADE)
    artTitle = models.CharField(max_length=500)
    artDesc = models.TextField()
    artImg = models.ImageField(upload_to='ArticleMaster')
    artStatus = models.BooleanField()
    

   
