from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Project, ReputationLog

# Register the models to make them manageable via the Django Admin interface
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin view for the Project model."""
    list_display = ('title', 'start_date')
    search_fields = ('title','description')

@admin.register(ReputationLog)
class ReputationLogAdmin(admin.ModelAdmin):
    """Admin view for the ReputationLog model."""
    list_display = ('user', 'points', 'reason', 'project', 'date')
    list_filter = ('project', 'user')