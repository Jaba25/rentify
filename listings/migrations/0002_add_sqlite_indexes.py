from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('listings', '0001_initial'),
    ]

    operations = [
        # Add SQLite-compatible indexes for common query patterns
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_listing_status_created_at_idx ON listings_listing (status, created_at);",
            reverse_sql="DROP INDEX IF EXISTS listings_listing_status_created_at_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_listing_status_price_idx ON listings_listing (status, price_per_day);",
            reverse_sql="DROP INDEX IF EXISTS listings_listing_status_price_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_listing_status_views_idx ON listings_listing (status, views, created_at);",
            reverse_sql="DROP INDEX IF EXISTS listings_listing_status_views_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_listing_category_status_idx ON listings_listing (category_id, status);",
            reverse_sql="DROP INDEX IF EXISTS listings_listing_category_status_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_listing_city_status_idx ON listings_listing (city, status);",
            reverse_sql="DROP INDEX IF EXISTS listings_listing_city_status_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_category_parent_active_idx ON listings_category (parent_id, is_active);",
            reverse_sql="DROP INDEX IF EXISTS listings_category_parent_active_idx;"
        ),
        migrations.RunSQL(
            "CREATE INDEX IF NOT EXISTS listings_category_slug_active_idx ON listings_category (slug, is_active);",
            reverse_sql="DROP INDEX IF EXISTS listings_category_slug_active_idx;"
        ),
    ]