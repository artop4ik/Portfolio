from django.shortcuts import get_object_or_404, render

from .models import BlogCategory, BlogPost, BlogTag, Experience, Project, Skill


PACKAGES = [
    {"key": "basic", "name": "Базовий", "price": 8000, "pages": 3,
     "description": "Для лендінгу або невеликого сайту-візитки.",
     "features": ["Адаптивний дизайн", "До 3 сторінок", "Форма зворотного зв’язку", "Базове SEO"]},
    {"key": "standard", "name": "Стандарт", "price": 18000, "pages": 6,
     "description": "Для бізнесу, якому потрібен сайт із власною CMS.",
     "features": ["Усе з базового", "До 6 сторінок", "Панель керування Django", "Інтеграція з картою"]},
    {"key": "premium", "name": "Преміум", "price": 35000, "pages": 10,
     "description": "Для складніших проєктів із потрібними інтеграціями.",
     "features": ["Усе зі стандарту", "До 10 сторінок", "Індивідуальний функціонал", "Підготовка до запуску"]},
]
EXTRAS = {"blog": ("Блог зі статтями", 4000), "multilingual": ("Друга мова", 5000), "analytics": ("Аналітика", 1500)}


def projects():
    return Project.objects.prefetch_related("technologies").order_by("pk")


def home(request):
    return render(request, "academy/home.html", {
        "projects": projects()[:3],
        "skills": Skill.objects.order_by("category", "name"),
        "experience": Experience.objects.order_by("-start_date"),
    })


def project_list(request):
    return render(request, "academy/projects.html", {"projects": projects()})


def contacts(request):
    return render(request, "academy/contacts.html", {"telegram_username": "TheMadK1ng"})


def project_detail(request, pk):
    project = get_object_or_404(projects(), pk=pk)
    return render(request, "academy/detail.html", {"project": project})


def pricing(request):
    selected_key = request.GET.get("package", "basic")
    selected = next((item for item in PACKAGES if item["key"] == selected_key), PACKAGES[0])
    try:
        pages = max(1, min(int(request.GET.get("pages", selected["pages"])), 50))
    except (TypeError, ValueError):
        pages = selected["pages"]
    selected_extras = [key for key in request.GET.getlist("extras") if key in EXTRAS]
    extra_pages = max(0, pages - selected["pages"])
    estimate = selected["price"] + extra_pages * 1200 + sum(EXTRAS[key][1] for key in selected_extras)
    return render(request, "academy/pricing.html", {
        "packages": PACKAGES,
        "extras": EXTRAS,
        "selected_package": selected,
        "selected_pages": pages,
        "selected_extras": selected_extras,
        "estimate": estimate,
        "calculated": "calculate" in request.GET,
    })


def blog_list(request):
    posts = BlogPost.objects.filter(published=True).select_related("category").prefetch_related("tags")
    category_slug = request.GET.get("category")
    tag_slug = request.GET.get("tag")
    active_category = None
    active_tag = None
    if category_slug:
        active_category = get_object_or_404(BlogCategory, slug=category_slug)
        posts = posts.filter(category=active_category)
    if tag_slug:
        active_tag = get_object_or_404(BlogTag, slug=tag_slug)
        posts = posts.filter(tags=active_tag)
    return render(request, "academy/blog.html", {
        "posts": posts,
        "categories": BlogCategory.objects.all(),
        "tags": BlogTag.objects.filter(posts__published=True).distinct(),
        "active_category": active_category,
        "active_tag": active_tag,
    })


def blog_detail(request, slug):
    post = get_object_or_404(
        BlogPost.objects.filter(published=True).select_related("category").prefetch_related("tags"),
        slug=slug,
    )
    return render(request, "academy/blog_detail.html", {"post": post})
