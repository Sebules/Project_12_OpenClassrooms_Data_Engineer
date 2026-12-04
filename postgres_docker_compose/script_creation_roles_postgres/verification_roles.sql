-- 5) Vérification, à lancer après un `dbt run` (true / false / true attendus)
SELECT
  has_table_privilege('db_lecteur',           'analytics.dim_salaries_data_confidentiel', 'SELECT') AS lecteur_voit_confidentiel,
  has_table_privilege('db_lecteur_restreint', 'analytics.dim_salaries_data_confidentiel', 'SELECT') AS restreint_voit_confidentiel,
  has_table_privilege('db_lecteur_restreint', 'analytics.dim_sports',                     'SELECT') AS restreint_voit_dim_sports;