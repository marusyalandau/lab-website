from django.db import models
from lab_team.models import TeamMember
from lab_publications.models import Publication

class ResearchTopic(models.Model):
    title       = models.TextField()
    description = models.TextField()
    lead        = models.ForeignKey(
                    TeamMember,
                    on_delete=models.SET_NULL,
                    blank=True,
                    null=True,
                    related_name='lead_research')
    publications = models.ManyToManyField(
                    Publication,
                    blank=True,
                    related_name='research')
    image        = models.ImageField(blank=True, upload_to='research/')

    def __str__(self):
        return self.title
