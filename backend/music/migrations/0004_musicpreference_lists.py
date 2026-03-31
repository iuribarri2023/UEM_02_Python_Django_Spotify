# Generated manually to migrate single-value preferences to lists.

from django.db import migrations, models


def migrate_preferences_to_lists(apps, schema_editor):
    MusicPreference = apps.get_model("music", "MusicPreference")

    for preference in MusicPreference.objects.all():
        artist = getattr(preference, "favorite_artist", "")
        song = getattr(preference, "favorite_song", "")

        preference.favorite_artists = [artist] if artist else []
        preference.favorite_songs = [song] if song else []
        preference.save(update_fields=["favorite_artists", "favorite_songs"])


class Migration(migrations.Migration):
    dependencies = [
        ("music", "0003_remove_favoritetrack_user_musicpreference_and_more"),
    ]

    operations = [
        migrations.AddField(
            model_name="musicpreference",
            name="favorite_artists",
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name="musicpreference",
            name="favorite_songs",
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.RunPython(migrate_preferences_to_lists, migrations.RunPython.noop),
        migrations.RemoveField(
            model_name="musicpreference",
            name="favorite_artist",
        ),
        migrations.RemoveField(
            model_name="musicpreference",
            name="favorite_song",
        ),
    ]
