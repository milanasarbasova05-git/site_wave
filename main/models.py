from django.db import models
from django.urls import reverse
from django.conf import settings


class AvailableManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_available=Tariff.Status.AVAILABLE)


class Tariff(models.Model):
    class Status(models.IntegerChoices):
        NOT_AVAILABLE = 0, 'Недоступен'
        AVAILABLE = 1, 'Доступен'

    cat = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='tariffs')
    title = models.CharField(max_length=255, verbose_name= 'Название')
    description = models.TextField(blank=True, verbose_name= 'Описание')
    price = models.IntegerField(default=0, verbose_name= 'Цена')
    speed = models.CharField(max_length=50, blank=True, verbose_name='Скорость')
    gb = models.IntegerField(default=0, verbose_name='Гигабайты')
    minutes = models.IntegerField(default=0, verbose_name='Минуты')
    time_create = models.DateTimeField(auto_now_add=True, verbose_name= 'Время создания')
    time_update = models.DateTimeField(auto_now=True, verbose_name= 'Время изменения')
    is_available = models.IntegerField(choices=Status.choices, default=Status.NOT_AVAILABLE, verbose_name= 'Доступность')
    slug = models.SlugField(max_length=255, db_index=True, unique=True)
    tags = models.ManyToManyField('Tag', blank=True, related_name='tariffs')
    details = models.OneToOneField('TariffDetails', on_delete=models.SET_NULL, null=True, blank=True, related_name='tariff')
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True, null=True, verbose_name='Фото')
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, related_name='tariffs', null=True, default=None, verbose_name='Автор')


    objects = models.Manager()
    available = AvailableManager()

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-price']
        verbose_name = 'Тариф'
        verbose_name_plural = 'Тарифы'

    def get_absolute_url(self):
        return reverse('tariff_detail', kwargs={'tariff_slug': self.slug})

class Category(models.Model):
    name = models.CharField(max_length=100, db_index=True, verbose_name='Категория')
    slug = models.SlugField(max_length=255, unique=True, db_index=True)

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', kwargs={'cat_slug': self.slug})

class Tag(models.Model):
    name = models.CharField(max_length=100, db_index=True)
    slug = models.SlugField(max_length=255, unique=True, db_index=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('tag', kwargs={'tag_slug': self.slug})

class TariffDetails(models.Model):
    connection_fee = models.IntegerField(default=0, verbose_name='Плата за подключение')
    contract_term = models.IntegerField(default=12, verbose_name='Срок договора (мес)')
    early_termination_fee = models.IntegerField(default=0, verbose_name='Штраф при расторжении')
    notes = models.TextField(blank=True, verbose_name='Примечания')

    def __str__(self):
        return f'Детали тарифа'


class UploadFile(models.Model):
    file = models.FileField(upload_to='uploads_model')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name