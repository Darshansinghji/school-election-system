from django.urls import path
from . import views

urlpatterns = [
    # Student
    path('elections/', views.ElectionListView.as_view()),
    path('vote/', views.VoteView.as_view()),
    path('results/', views.ResultsView.as_view()),
    path('settings/', views.ElectionSettingsView.as_view()),

    # Admin
    path('admin-elections/', views.AdminElectionView.as_view()),
    path('admin-candidates/', views.AdminCandidateView.as_view()),
    path('admin-candidates/<int:pk>/', views.AdminCandidateDetailView.as_view()),
    path('admin-settings/', views.ElectionSettingsView.as_view()),
    path('reset-votes/', views.ResetVotesView.as_view()),
]
