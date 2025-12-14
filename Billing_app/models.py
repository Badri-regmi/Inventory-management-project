from django.db import models

# Create your models here.
class bill(models.Model):
    Payment_type1 =[
        ('Payble Amount','Payble Amount'),
        ('Paid Amount', 'Paid Amount'),
        ('Due Amount','Due Amount'),
    ]

    
    bill_number = models.IntegerField()
    sender_name = models.CharField(max_length=255)
    reciever_name = models.CharField(max_length=255)
    particular = models.CharField(max_length=255)
    qty = models.IntegerField()
    amount = models.IntegerField()
    VAT_amount = models.IntegerField()
    recieve_amount = models.IntegerField()
    status = models.CharField(max_length=15, choices=Payment_type1)



  


def __str__(self):
    return self.sender_name, self.reciever_name
