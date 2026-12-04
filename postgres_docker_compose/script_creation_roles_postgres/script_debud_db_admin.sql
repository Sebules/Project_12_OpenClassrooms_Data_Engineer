-- Transférer la propriété de toutes les vues et tables du schéma analytics vers db_admin

DO $$
DECLARE
    obj RECORD;
BEGIN
    FOR obj IN
        SELECT
            tablename AS object_name,
            'TABLE' AS object_type
        FROM pg_tables
        WHERE schemaname = 'analytics'

        UNION ALL

        SELECT
            viewname AS object_name,
            'VIEW' AS object_type
        FROM pg_views
        WHERE schemaname = 'analytics'
    LOOP
        IF obj.object_type = 'TABLE' THEN
            EXECUTE format(
                'ALTER TABLE analytics.%I OWNER TO db_admin',
                obj.object_name
            );
        ELSE
            EXECUTE format(
                'ALTER VIEW analytics.%I OWNER TO db_admin',
                obj.object_name
            );
        END IF;
    END LOOP;
END
$$;