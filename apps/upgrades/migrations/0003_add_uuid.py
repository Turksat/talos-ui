import uuid

from django.db import migrations, models

MODELS = ['UpgradeJob']


def populate_uuids(apps, schema_editor):
    for model_name in MODELS:
        Model = apps.get_model('upgrades', model_name)
        for obj in Model.objects.filter(uuid__isnull=True).only('pk'):
            obj.uuid = uuid.uuid4()
            obj.save(update_fields=['uuid'])


class Migration(migrations.Migration):

    dependencies = [
        ('upgrades', '0002_add_status_index'),
    ]

    operations = [
        migrations.AddField(
            model_name='upgradejob',
            name='uuid',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.RunPython(populate_uuids, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='upgradejob',
            name='uuid',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
    ]
