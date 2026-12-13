from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("cms", "0007_navigation_settings"),
    ]

    operations = [
        migrations.AddField(
            model_name="navbar",
            name="sticky",
            field=models.BooleanField(
                default=False,
                help_text="Keep the navbar at the top of the screen while visitors scroll.",
                verbose_name="Sticky navbar",
            ),
        ),
    ]
