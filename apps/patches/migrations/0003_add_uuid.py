import uuid

from django.db import migrations, models

MODELS = ['PatchTemplate', 'PatchJob']


def populate_uuids(apps, schema_editor):
    for model_name in MODELS:
        Model = apps.get_model('patches', model_name)
        for obj in Model.objects.filter(uuid__isnull=True).only('pk'):
            obj.uuid = uuid.uuid4()
            obj.save(update_fields=['uuid'])


class Migration(migrations.Migration):

    dependencies = [
        ('patches', '0002_add_status_index'),
    ]

    operations = [
        migrations.AddField(
            model_name='patchtemplate',
            name='uuid',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.AddField(
            model_name='patchjob',
            name='uuid',
            field=models.UUIDField(editable=False, null=True),
        ),
        migrations.RunPython(populate_uuids, migrations.RunPython.noop),
        migrations.AlterField(
            model_name='patchtemplate',
            name='uuid',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
        migrations.AlterField(
            model_name='patchjob',
            name='uuid',
            field=models.UUIDField(default=uuid.uuid4, editable=False, unique=True),
        ),
    ]
