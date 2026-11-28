from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("fakeaccountapp", "0007_projectmetadata"),
    ]

    operations = [
        migrations.AddField(
            model_name="projectmetadata",
            name="is_published",
            field=models.BooleanField(default=False),
        ),
    ]
