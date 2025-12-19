from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User


class Project(models.Model):
    """
    Represents a university group project.
    Stores details about the project and links to team members.
    """
    title = models.CharField(max_length=200, help_text="The name of the project")
    description = models.TextField(help_text="Detailed description of the project")
    start_date = models.DateField(auto_now_add=True, help_text="Date when the project was created")

    # Link the project to multiple users (Team members)
    members = models.ManyToManyField(User, related_name='projects', help_text="Team members working on this project")

    def __str__(self):
        """Returns the string representation of the project (its title)."""
        return self.title


class ReputationLog(models.Model):
    """
    Logs changes in reputation scores for users within a project.
    Tracks points added or deducted along with the reason.
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, help_text="The user whose score is being adjusted")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, help_text="The project related to this score change")
    points = models.IntegerField(help_text="Points added (positive) or deducted (negative)")
    reason = models.CharField(max_length=255, help_text="Reason for the score change (e.g., 'Missed meeting')")
    date = models.DateTimeField(auto_now_add=True, help_text="Timestamp of the record")

    def __str__(self):
        """Returns a readable summary of the log entry."""
        return f"{self.user.username}: {self.points} pts ({self.reason})"