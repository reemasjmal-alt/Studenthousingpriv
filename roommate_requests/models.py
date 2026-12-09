from django.db import models
from django.contrib.auth.models import User
from django.db.models import F, Q
from housing.models import HousingListing


class RoommateRequest(models.Model):

    sender = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='sent_roommate_requests'
    )

    receiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='received_roommate_requests'
    )

    housing_listing = models.ForeignKey(
        HousingListing,
        on_delete=models.CASCADE,
        related_name='roommate_requests',
        null=True,
        blank=True
    )

    request_date = models.DateTimeField(auto_now_add=True)

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    ]

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['sender', 'receiver'],
                name='unique_roommate_request'
            ),
            models.CheckConstraint(
                condition=~Q(sender=F('receiver')),
                name='prevent_self_roommate_request'
            ),
        ]

    def __str__(self):
        return f"{self.sender.username} -> {self.receiver.username}"