from django.db import models
from django.utils.text import slugify

# Create your models here.
class Base(models.Model):
   pass

class Project(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    image = models.ImageField(upload_to='project_images/', null=True, blank=True)
    technologies = models.ManyToManyField('Skill', related_name='projects')
    Githublink = models.URLField(max_length=200, null=True, blank=True)
    def __str__(self):
        return self.name


class Skill(models.Model):
    name = models.CharField(max_length=100, verbose_name="Навичка")
    level = models.IntegerField(default=50, verbose_name="Рівень володіння (%)")  # для прогрес-бару
    category = models.CharField(max_length=50, verbose_name="Категорія (напр. Backend, Frontend)")

    def __str__(self):
        return f"{self.name} ({self.level}%)"

class Experience(models.Model):
    company_name = models.CharField(max_length=100, verbose_name="Назва компанії")
    position = models.CharField(max_length=100, verbose_name="Посада")
    start_date = models.DateField(verbose_name="Дата початку")
    end_date = models.DateField(null=True, blank=True, verbose_name="Дата закінчення")  # null для поточної роботи
    description = models.TextField(verbose_name="Опис обов'язків та досягнень")

    def __str__(self):
        return f"{self.position} at {self.company_name}"


class BlogCategory(models.Model):
    name = models.CharField(max_length=80, unique=True, verbose_name="Назва")
    slug = models.SlugField(max_length=90, unique=True, verbose_name="URL")

    class Meta:
        ordering = ["name"]
        verbose_name = "категорія блогу"
        verbose_name_plural = "категорії блогу"

    def __str__(self):
        return self.name


class BlogTag(models.Model):
    name = models.CharField(max_length=40, unique=True, verbose_name="Назва")
    slug = models.SlugField(max_length=50, unique=True, verbose_name="URL")

    class Meta:
        ordering = ["name"]
        verbose_name = "тег блогу"
        verbose_name_plural = "теги блогу"

    def __str__(self):
        return self.name


class BlogPost(models.Model):
    title = models.CharField(max_length=180, verbose_name="Заголовок")
    slug = models.SlugField(max_length=200, unique=True, blank=True, verbose_name="URL")
    excerpt = models.CharField(max_length=280, verbose_name="Короткий опис")
    body = models.TextField(verbose_name="Текст статті")
    category = models.ForeignKey(
        BlogCategory, on_delete=models.PROTECT, related_name="posts", verbose_name="Категорія"
    )
    tags = models.ManyToManyField(BlogTag, blank=True, related_name="posts", verbose_name="Теги")
    published = models.BooleanField(default=False, verbose_name="Опубліковано")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Створено")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Оновлено")

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "стаття блогу"
        verbose_name_plural = "статті блогу"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title, allow_unicode=True) or "stattya"
            candidate = base_slug
            suffix = 2
            while BlogPost.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f"{base_slug}-{suffix}"
                suffix += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
