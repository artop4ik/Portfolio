from django.db import migrations


def group_existing_skills(apps, schema_editor):
    Skill = apps.get_model("academy", "Skill")
    Skill.objects.filter(name="FastApi").update(category="Backend")
    Skill.objects.filter(name="TelegramBots").update(category="Backend")


class Migration(migrations.Migration):
    dependencies = [("academy", "0003_seed_profile_skills")]

    operations = [migrations.RunPython(group_existing_skills, migrations.RunPython.noop)]
