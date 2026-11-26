--sportdatasolution_dbt_projet/models/marts/dim_contracts.sql
{{ config(materialized='table',
    post_hook = [
                
        "CREATE INDEX IF NOT EXISTS idx_dim_contract_type
        ON {{this}} (contract_type)",
            
    ])}}
SELECT
    contract_type,
    signification
FROM {{ref('contract_types')}}
