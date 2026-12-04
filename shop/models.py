from django.db import models

class Product(models.Model):

    product_name = models.CharField(max_length=50)
    description = models.CharField(max_length=300)
    price = models.IntegerField(default=0)
    category = models.CharField(max_length=60, default="")
    subcategory = models.CharField(max_length=60, default="")
    img = models.ImageField(upload_to='shop/images', default="")
    list_date = models.DateField()

    def __str__(self):
        return f"{self.product_name} - {self.description}"


class Contact(models.Model):
    contact_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50,)
    email = models.CharField(max_length=70)
    phone = models.IntegerField()
    desc = models.CharField(max_length=500, default="")

    def __str__(self):
        return self.name

class Orders(models.Model):
    order_id = models.AutoField(primary_key=True)
    items_json = models.CharField(max_length=5000)
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, default="")
    state = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=100)

    def __str__(self):
            return f"{self.name}"

class OrderUpdate(models.Model):
    update_id  = models.AutoField(primary_key=True)
    order_id = models.IntegerField(max_length=50)
    update_desc = models.CharField(max_length=5000)
    timestamp = models.DateField(auto_now_add=True)

    def __str__(self):
         return str(self.order_id)









