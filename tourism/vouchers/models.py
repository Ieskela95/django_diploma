from django.db import models
from users.models import User
# Create your models here.
 

class Tour(models.Model):
    hotel = models.CharField('Название отели',max_length = 256)
    country = models.CharField('Страна',max_length = 128)
    city = models.CharField('Город',max_length = 128)
    image = models.ImageField('Картинка', upload_to='images')
    trip = models.BooleanField('Экскурсия')
    transfer = models.BooleanField('Трансфер')
    flight = models.BooleanField('С рейсом')
    duration = models.IntegerField('Продолжительность')
    price = models.DecimalField('Цена',max_digits=12,decimal_places=2)
    food_included = models.BooleanField('Питание включено')
    
    def __str__(self):
        return self.hotel
    
    class Meta:
        verbose_name = 'Тур'
        verbose_name_plural = 'Туры'

        

class Artiles(models.Model):
    title = models.CharField('Название',max_length = 50)
    anons = models.CharField('Анонс',max_length = 256)
    image = models.ImageField('Картинка', upload_to='images')
    full_text = models.TextField('Статья')
    data = models.DateField('Дата публикации')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'

class Decor(models.Model):
    User= models.ForeignKey(to = User, on_delete = models.CASCADE)
    Tour = models.ForeignKey(to = Tour, on_delete = models.CASCADE)
    quantity = models.PositiveSmallIntegerField(default=0)
    created_timestamp = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f'Корзина для {self.username} | Тур: {self.Tour.hotel}'

    