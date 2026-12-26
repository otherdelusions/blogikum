from django.db import models
from django.utils import timezone


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(
            is_published=True,
            pub_date__lte=timezone.now(),
            category__is_published=True,
        )

    def visible_to(self, user):
        if user.is_authenticated:
            return self.published() | self.filter(author=user)
        return self.published()

    def with_details(self):
        return self.select_related('author', 'category', 'location')

    def for_list(self):
        return self.with_details().annotate(
            comment_count=models.Count('comments')
        ).order_by(*self.model._meta.ordering)
