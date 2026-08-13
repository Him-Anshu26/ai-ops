from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("monitoring", "0003_enable_pg_trgm"),
    ]

    operations = [
        migrations.RunSQL(
            sql="""
                CREATE INDEX idx_log_message_trgm
                ON monitoring_log
                USING gin (message gin_trgm_ops);
            """,
            reverse_sql="""
                DROP INDEX IF EXISTS idx_log_message_trgm;
            """,
        ),
    ]