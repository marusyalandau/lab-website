
from django.shortcuts import render
from .models import TeamDescription, Professor, TeamMember

def team_view(request):
    """Team description"""
    team_title = TeamDescription.objects.first()

    """Professor description"""
    professor = Professor.objects.first()

    """Display the team page with all members organized by role"""

    # Get team members organized by role
    permanent_team = TeamMember.objects.filter(role__in=['pi', 'ta', 'secretary'])
    postdocs = TeamMember.objects.filter(role='postdoc')
    phds = TeamMember.objects.filter(role='phd')
    students = TeamMember.objects.filter(role='student')

    members = {
        'permanent_team': permanent_team,
        'postdocs': postdocs,
        'phds': phds,
        'students': students
    }

    return render(request, 'team.html', {
        'title': team_title,
        'professor': professor,
        'team_members': members
    }
    )