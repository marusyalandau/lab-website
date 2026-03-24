from django.db import models

class Publication(models.Model):
    authors = models.CharField(max_length=500, help_text="Comma-separated author list")
    title = models.CharField(max_length=300)
    journal_name = models.CharField(max_length=200)
    journal_details = models.CharField(max_length=200, blank=True)
    pub_date = models.DateField()
    doi_link = models.URLField(blank=True)
    image = models.ImageField(blank=True, upload_to='articles/')
    notes = models.TextField(blank=True)
    is_chapter = models.BooleanField(default=False, help_text="Check this if this record is a book chapter")

    class Meta:
        ordering = ['-pub_date', 'title']

    def __str__(self):
        return self.title
