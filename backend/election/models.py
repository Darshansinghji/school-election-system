from django.db import models

class Election(models.Model):
    """A votable position/category - e.g. Head Boy, Head Girl, Agni House Captain"""
    GROUP_CHOICES = [
        ('school', 'School Leadership'),
        ('agni', 'Agni House'),
        ('vayu', 'Vayu House'),
        ('jal', 'Jal House'),
        ('prithvi', 'Prithvi House'),
    ]
    name = models.CharField(max_length=100)  # e.g. "Head Boy", "House Captain"
    group = models.CharField(max_length=20, choices=GROUP_CHOICES, default='school')
    order = models.IntegerField(default=0)  # display order
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['group', 'order']

    def __str__(self):
        return f"{self.get_group_display()} - {self.name}"

class Candidate(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='candidates')
    name = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='candidates/', blank=True, null=True)
    class_name = models.CharField(max_length=20, blank=True)
    motto = models.TextField(blank=True)
    vote_count = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.election.name})"

class ElectionSettings(models.Model):
    is_open = models.BooleanField(default=True)
    election_title = models.CharField(max_length=200, default='School Election 2024')
    school_name = models.CharField(max_length=200, default='My School')

    class Meta:
        verbose_name = 'Election Settings'

    def __str__(self):
        return self.election_title

    @classmethod
    def get_settings(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

class Vote(models.Model):
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name='votes')
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='votes')
    voter_id = models.CharField(max_length=100)
    voter_house = models.CharField(max_length=20, blank=True)
    voted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('voter_id', 'election')

    def __str__(self):
        return f"Vote for {self.candidate.name} by {self.voter_id}"
