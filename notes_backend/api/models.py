from django.db import models


class Note(models.Model):
    """
    Note model representing a user note with a title and content and timestamps.
    """
    title = models.CharField(max_length=200, help_text="Short title for the note (max 200 chars).")
    content = models.TextField(blank=True, help_text="Full text content of the note.")
    created_at = models.DateTimeField(auto_now_add=True, help_text="Timestamp when the note was created.")
    updated_at = models.DateTimeField(auto_now=True, help_text="Timestamp when the note was last updated.")

    def __str__(self) -> str:
        return f"{self.title} ({self.pk})"

    class Meta:
        ordering = ["-updated_at"]
