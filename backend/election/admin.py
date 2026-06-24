from django.contrib import admin
from .models import Election, Candidate, ElectionSettings, Vote

@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ['name', 'group', 'order', 'is_active']
    list_filter = ['group', 'is_active']

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ['name', 'election', 'class_name', 'vote_count', 'is_active']
    list_filter = ['election', 'is_active']

@admin.register(ElectionSettings)
class ElectionSettingsAdmin(admin.ModelAdmin):
    list_display = ['election_title', 'school_name', 'is_open']

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ['candidate', 'election', 'voter_id', 'voter_house', 'voted_at']
    list_filter = ['election', 'voter_house']
