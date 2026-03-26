from django.contrib import admin
from .models import Candidate


# admin.site.register(Candidate)

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ("first_name",
                     "last_name",
        "job_title",
        "location",
        "email",
        "skills", 
    )

    search_fields = (
         "last_name",
        "job_title",
        "location",
        "email",
    
    )
