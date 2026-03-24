from django.db import models
from django_ckeditor_5.fields import CKEditor5Field


class TeamDescription(models.Model):
    title = models.CharField(
        max_length=200,
        help_text="Main title of team page",
        default="OUR TEAM"
    )
    description = CKEditor5Field(
        help_text="Lab team description",
        default="""
We are an international research group united by a passion for science.
Every week, we gather for lively lab discussions to share fresh ideas and troubleshoot experiments together.
Students are warmly invited to join our team, whether you're seeking a thesis project or hands-on training.
"""
    )

    group_photo = models.ImageField(upload_to='team_photos/', blank=True, null=True)

    class Meta:
        verbose_name = "Team page description"
        verbose_name_plural = "Team page description"

    def __str__(self):
        return "Team page description"
    

class Professor(models.Model):
    professor_photo = models.ImageField(upload_to='team_photos/', blank=True, null=True)
    full_name = models.CharField(max_length=255, default="Professor Dr. Bruce Morgan")
    email = models.EmailField(default="bruce.morgan@uni-saarland.de")
    cv_title = models.CharField(
        max_length=255,
        default="CURRICULUM VITAE"
    )
    cv_now = cv_text = models.TextField(
        help_text="current position",
        default="Since 2018: Professorship for biochemistry at Saarland University.")
    cv_text = models.TextField(
        help_text="CV history",
        default="""
2016 - 2018: Junior Professor for Cellular Biochemistry at TU Kaiserslautern;
2015 - 2016: Group Leader at TU Kaiserslautern;
2012 - 2015: Postdoc at GCRC, Heidelberg with Tobias Dick;
2010 - 2011: Visiting scientist fellowship at GCRC, Heidelberg with Tobias Dick;
2009 - 2009: EMBO short-term fellowship at GCRC, Heidelberg with Tobias Dick;
2009 - 2009: Postdoc at the University of Manchester (UK) with Neil Bulleid;
2007 - 2009: Postdoc at the University of Manchester (UK) with Hui Lu;
2004 - 2007: PhD at the University of Manchester (UK) with Hui Lu;
2000 - 2003: BSc (Hons) Microbiology at the University of Wales, Cardiff.
"""
    )

    def __str__(self):
        return self.full_name


class TeamMember(models.Model):
    """Model for lab team members"""

    ROLE_CHOICES = [
        ('professor', 'Professor'),
        ('pi', 'Principal investigator'),
        ('ta', 'Technical assistant'),
        ('postdoc', 'PostDoc'),
        ('phd', 'PhD student'),
        ('student', 'Master/bachelor student'),
        ('alumni', 'Alumni'),
        ('secretary', 'Secretary'),
    ]

    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, choices=ROLE_CHOICES)
    bio = models.TextField(blank=True, null=True)
    photo = models.ImageField(upload_to='team_photos/', blank=True, null=True)
    email = models.EmailField(blank=True)
    order = models.IntegerField(default=0, help_text="Order in which to display member")

    class Meta:
        ordering = ['role', 'order', 'name']

    def __str__(self):
        return f"{self.name} - {self.get_role_display()}"
