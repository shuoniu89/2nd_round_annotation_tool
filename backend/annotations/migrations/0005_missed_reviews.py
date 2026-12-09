from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('annotations', '0004_assignment'),
    ]

    operations = [
        migrations.AddField(
            model_name='annotation',
            name='missed_reviews',
            field=models.JSONField(default=dict),
        ),
    ]
