from django.db import models
from django.contrib.auth.models import AbstractUser, User
from django.utils.translation import gettext_lazy as _

class Item(models.Model):
    name = models.CharField(_("Название"), max_length=100)
    price = models.DecimalField(_("Цена"), max_digits=10, decimal_places=2)
    quantity = models.IntegerField(_('Количество'))
    release_date = models.DateField(_("Дата релиза"))
    genre = models.CharField(_("Жанр"), max_length=50)
    image = models.ImageField(upload_to='images/', blank=True, null=True,
                              default="images/default.jpg")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _("Предмет")
        verbose_name_plural = _("Предметы")

class CustomUser(AbstractUser):
    pass

class ShoppingCartItem(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)


    def __str__(self):
        return f"{self.item.name} {self.quantity} {self.user.username}"