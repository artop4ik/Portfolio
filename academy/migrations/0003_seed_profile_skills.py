from django.db import migrations


SKILLS = [
    ("Python", "Backend"),
    ("Django", "Backend"),
    ("HTML", "Frontend"),
    ("CSS", "Frontend"),
    ("JavaScript", "Frontend"),
    ("Git", "Інструменти"),
    ("VS Code", "Інструменти"),
    ("Bootstrap", "Інструменти"),
    ("Робота в команді", "Soft skills"),
    ("Самонавчання", "Soft skills"),
]


def add_profile_skills(apps, schema_editor):
    Skill = apps.get_model("academy", "Skill")
    for name, category in SKILLS:
        skill = Skill.objects.filter(name=name).first()
        if skill is None:
            Skill.objects.create(name=name, category=category, level=50)
        elif name == "Django" and skill.category == "all":
            skill.category = category
            skill.save(update_fields=["category"])


class Migration(migrations.Migration):
    dependencies = [("academy", "0002_blogcategory_blogtag_blogpost")]

    operations = [migrations.RunPython(add_profile_skills, migrations.RunPython.noop)]
