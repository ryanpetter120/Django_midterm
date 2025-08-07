from django.db import models

# class Position(models.Model):
#     name = models.CharField(max_length=100)

#     def __str__(self):
#         return self.name


class Position(models.Model):
    position_name = models.CharField(max_length=100)

    def __str__(self):
        return self.position_name
