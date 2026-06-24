from rest_framework import serializers
from .models import Election, Candidate, ElectionSettings, Vote

class CandidateSerializer(serializers.ModelSerializer):
    photo_url = serializers.SerializerMethodField()

    class Meta:
        model = Candidate
        fields = ['id', 'name', 'election', 'photo', 'photo_url', 'class_name', 'motto', 'vote_count', 'is_active']

    def get_photo_url(self, obj):
        if obj.photo:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.photo.url)
        return None

class ElectionSerializer(serializers.ModelSerializer):
    candidates = serializers.SerializerMethodField()
    group_display = serializers.CharField(source='get_group_display', read_only=True)

    class Meta:
        model = Election
        fields = ['id', 'name', 'group', 'group_display', 'order', 'is_active', 'candidates']

    def get_candidates(self, obj):
        candidates = obj.candidates.filter(is_active=True).order_by('name')
        return CandidateSerializer(candidates, many=True, context=self.context).data

class ElectionSettingsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ElectionSettings
        fields = '__all__'

class VoteSerializer(serializers.Serializer):
    candidate_id = serializers.IntegerField()
    voter_id = serializers.CharField(max_length=100)
    voter_house = serializers.CharField(max_length=20)
