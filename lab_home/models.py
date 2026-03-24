from django.db import models
from django_ckeditor_5.fields import CKEditor5Field


class HeroText(models.Model):
    title = models.CharField(
        max_length=200,
        help_text="Main title on the homepage",
        default="Welcome to the Bruce Morgan Lab"
    )
    description = CKEditor5Field(
        help_text="Hero text, supports multiple paragraphs",
        default="""
Our group is focused on investigating the complex interplay between cellular metabolism and cellular redox processes.
We develop novel technologies and apply them to uncover how redox metabolism drives cellular decision making and regulation.
"""
    )

    main_photo = models.ImageField(upload_to='main_photos/', blank=True, null=True)

    class Meta:
        verbose_name = "Lab title and description"
        verbose_name_plural = "Lab title and description"

    def __str__(self):
        return "Lab title and description"

class News(models.Model):
    """Model for storing news items."""
    
    date = models.DateField(
        help_text="Start date of the news/event"
    )
    last_date = models.DateField(
        blank=True,
        null=True,
        help_text="End date of the news/event (optional, for duration)"
    )
    title = models.CharField(
        max_length=500,
        help_text="Title of the news item"
    )
    description = CKEditor5Field(
        blank=True,
        null=True,
        help_text="Full description/content. Use the toolbar buttons to format text."
    )

    class Meta:
        verbose_name = "News item"
        verbose_name_plural = "News item"
        ordering = ['-date']
    
    def __str__(self):
        if self.last_date:
            return f"{self.title} ({self.date} - {self.last_date})"
        return f"{self.title} ({self.date})"


class Picture(models.Model):
    """Model for storing pictures related to news items."""
    
    news = models.ForeignKey(
        News, 
        on_delete=models.CASCADE, 
        related_name='pictures',
        help_text="The news item this picture belongs to"
    )
    image = models.ImageField(
        upload_to='news_pictures/',
        help_text="Picture for the news item"
    )
    
    class Meta:
        verbose_name = "News picture"
        verbose_name_plural = "News pictures"
    
    def __str__(self):
        return f"Picture for {self.news.title}"