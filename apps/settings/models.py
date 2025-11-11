from django.db import models

# Create your models here.

class Settings(models.Model):
    name_site = models.CharField(max_length=250,verbose_name="Название сайта")
    description_site = models.TextField(verbose_name="Описание сайта")
    logo_site = models.ImageField(upload_to = "logo/",verbose_name="Логотип сайта")
    email = models.EmailField(verbose_name="Электронная почта")
    number_site = models.CharField(max_length=15,verbose_name="Номер телефона")
    work_time = models.CharField(max_length=255, verbose_name="Время до скольки мы работаем")
    locate = models.TextField(verbose_name="Адрес")
    wk = models.URLField(verbose_name="WK",blank=True,unique=True)
    telegram = models.URLField(verbose_name="Telegram",blank=True,unique=True)
    youtube = models.URLField(verbose_name="Youtube",blank=True,unique=True)

    def __str__(self):
        return self.name_site

    class Meta:
        verbose_name="Настройка сайта"
        verbose_name_plural="Настройка сайта"