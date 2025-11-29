from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify
# Create your models here.
User = get_user_model()

class BLogPost(models.Model):
    title = models.CharField(max_length=35, unique=True, verbose_name='titre')
    slug = models.SlugField(max_length=35, blank=True, unique=True)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    published = models.BooleanField(default=False, verbose_name="publié")
    on_created = models.DateField(blank=True, null=True)
    last_updated = models.DateTimeField(auto_now=True)
    content = models.TextField(blank=True, verbose_name="contenu")



    class Meta:
        ordering = ['-on_created']
        verbose_name = 'article'

    def __str__(self):
        return self.title

    def save(self, *args, **kwars):
        if not self.slug:
            self.slug = slugify(self.title)

        super(). save(*args, **kwars)