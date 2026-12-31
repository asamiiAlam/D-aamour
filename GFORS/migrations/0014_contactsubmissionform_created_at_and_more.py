from django.db import migrations, models
from django.utils import timezone


class Migration(migrations.Migration):

    dependencies = [
        ('GFORS', '0013_alter_productdetailedbenefits_product'),
    ]

    operations = [
        migrations.AddField(
            model_name='contactsubmissionform',
            name='created_at',
            field=models.DateTimeField(
                auto_now_add=True,
                default=timezone.now
            ),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name='contactsubmissionform',
            name='is_read',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='contactsubmissionform',
            name='updated_at',
            field=models.DateTimeField(auto_now=True),
        ),
    ]