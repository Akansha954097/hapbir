from django.db import models


class Memory(models.Model):
    title = models.CharField(max_length=200, blank=True, help_text="e.g. Our First Date, Beach Trip")
    caption = models.TextField(help_text="Special memory or feeling about this moment")
    image = models.ImageField(upload_to='memories/')
    date_taken = models.DateField(null=True, blank=True, help_text="When did this happen?")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_taken', '-created_at']

    def __str__(self):
        return self.title or f"Memory #{self.id}"


class LoveNote(models.Model):
    title = models.CharField(max_length=200, default="Happy Birthday, My Love ❤️")
    message = models.TextField(default="You are the most precious gift in my life...")
    special_reasons = models.TextField(
        blank=True,
        help_text="One cute reason per line why you love him"
    )
    signature = models.CharField(max_length=100, default="With all my love ❤️")
    updated_at = models.DateTimeField(auto_now=True)

    def get_reasons_list(self):
        if not self.special_reasons:
            return []
        return [r.strip() for r in self.special_reasons.splitlines() if r.strip()]

    def __str__(self):
        return self.title
