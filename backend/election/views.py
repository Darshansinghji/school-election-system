from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from .models import Election, Candidate, ElectionSettings, Vote
from .serializers import ElectionSerializer, CandidateSerializer, ElectionSettingsSerializer, VoteSerializer

class ElectionListView(APIView):
    """Get all active elections with their candidates grouped (for student voting page)"""
    def get(self, request):
        elections = Election.objects.filter(is_active=True).order_by('group', 'order')
        serializer = ElectionSerializer(elections, many=True, context={'request': request})
        return Response(serializer.data)

class AdminElectionView(APIView):
    """Admin: list/create elections (categories like Head Boy, House Captain - Agni, etc)"""
    def get(self, request):
        elections = Election.objects.all().order_by('group', 'order')
        serializer = ElectionSerializer(elections, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = ElectionSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=400)

class AdminCandidateView(APIView):
    def get(self, request):
        candidates = Candidate.objects.all().order_by('election', 'name')
        serializer = CandidateSerializer(candidates, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = CandidateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=400)

class AdminCandidateDetailView(APIView):
    def get_object(self, pk):
        try:
            return Candidate.objects.get(pk=pk)
        except Candidate.DoesNotExist:
            return None

    def put(self, request, pk):
        candidate = self.get_object(pk)
        if not candidate:
            return Response({'error': 'Not found'}, status=404)
        serializer = CandidateSerializer(candidate, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        candidate = self.get_object(pk)
        if not candidate:
            return Response({'error': 'Not found'}, status=404)
        candidate.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class VoteView(APIView):
    def post(self, request):
        settings = ElectionSettings.get_settings()
        if not settings.is_open:
            return Response({'error': 'Election is closed. Voting is not allowed.'}, status=400)

        serializer = VoteSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        candidate_id = serializer.validated_data['candidate_id']
        voter_id = serializer.validated_data['voter_id'].strip().upper()
        voter_house = serializer.validated_data['voter_house'].strip().lower()

        try:
            candidate = Candidate.objects.get(pk=candidate_id, is_active=True)
        except Candidate.DoesNotExist:
            return Response({'error': 'Candidate not found'}, status=404)

        election = candidate.election

        # Restrict: a student may vote in 'school' elections (Head Boy/Head Girl)
        # and ONLY in their own house's election, never another house's.
        if election.group != 'school' and election.group != voter_house:
            return Response({'error': f"You belong to a different house. You can't vote for {election.get_group_display()}."}, status=403)

        already_voted = Vote.objects.filter(voter_id=voter_id, election=election).exists()
        if already_voted:
            return Response({'error': f'You have already voted for {election.name} ({election.get_group_display()}).'}, status=400)

        with transaction.atomic():
            Vote.objects.create(candidate=candidate, election=election, voter_id=voter_id, voter_house=voter_house)
            candidate.vote_count += 1
            candidate.save()

        return Response({'success': True, 'message': f'Vote cast for {candidate.name}!'})

class ResultsView(APIView):
    """Get election results grouped by election/category"""
    def get(self, request):
        elections = Election.objects.filter(is_active=True).order_by('group', 'order')
        results = []
        total_votes = Vote.objects.count()
        for e in elections:
            candidates = e.candidates.filter(is_active=True).order_by('-vote_count')
            results.append({
                'election_id': e.id,
                'election_name': e.name,
                'group': e.group,
                'group_display': e.get_group_display(),
                'candidates': CandidateSerializer(candidates, many=True, context={'request': request}).data
            })
        return Response({'results': results, 'total_votes': total_votes})

class ElectionSettingsView(APIView):
    def get(self, request):
        settings = ElectionSettings.get_settings()
        serializer = ElectionSettingsSerializer(settings)
        return Response(serializer.data)

    def put(self, request):
        settings = ElectionSettings.get_settings()
        serializer = ElectionSettingsSerializer(settings, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

class ResetVotesView(APIView):
    def post(self, request):
        Vote.objects.all().delete()
        Candidate.objects.all().update(vote_count=0)
        return Response({'success': True, 'message': 'All votes have been reset.'})
