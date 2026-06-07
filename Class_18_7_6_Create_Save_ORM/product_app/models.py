from django.db import models

class ProductModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    category = models.CharField(max_length=100, null=True)
    price = models.PositiveIntegerField(null=True)
    qty = models.PositiveIntegerField(null=True)
    image = models.ImageField(upload_to='media/pro_img', null=True)

    sts  = [
        ('Available', 'Available'),
        ('Out of Stock', 'Out of Stock'),
    ]
    
    status = models.CharField(choices=sts, max_length=30, null=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.name} == {self.category} == {self.price} == {self.qty} == {self.image} == {self.status} == {self.created_at}"


class CustomerModel(models.Model):
    name = models.CharField(max_length=100, null=True)
    email = models.EmailField(max_length=100, null=True)
    phone = models.CharField(max_length=100, null=True)

    def __str__(self):
        return f"{self.name} == {self.email} == {self.phone}"