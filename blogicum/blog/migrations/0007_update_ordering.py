from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0006_post_image_comment'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='comment',
            options={'default_related_name': 'comments', 'ordering': ('created_at',), 'verbose_name': 'комментарий', 'verbose_name_plural': 'Комментарии'},
        ),
        migrations.AlterModelOptions(
            name='post',
            options={'default_related_name': 'posts', 'ordering': ('-pub_date', '-created_at'), 'verbose_name': 'публикация', 'verbose_name_plural': 'Публикации'},
        ),
    ]
