from django.db import models


class Series(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    genre = models.CharField(max_length=100)
    release_year = models.IntegerField()

    poster = models.ImageField(upload_to='series_posters/')

    video_file = models.FileField(
        upload_to='series_videos/',
        blank=True,
        null=True
    )

    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title