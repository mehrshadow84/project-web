from django.conf import settings
from django.db import models
from books.models import Book


class Loan(models.Model):

    class Status(models.TextChoices):
        PENDING = 'pending', 'در انتظار تأیید'
        BORROWED = 'borrowed', 'امانت گرفته شده'
        RETURNED = 'returned', 'بازگردانده شده'
        REJECTED = 'rejected', 'رد شده'

    member = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='loans'
    )

    book = models.ForeignKey(
        Book,
        on_delete=models.PROTECT,
        related_name='loans'
    )

    borrow_date = models.DateField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    return_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.member} - {self.book}'