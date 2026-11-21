{{config(materialized='view')}}

SELECT * FROM{{source('database_dss', 'hr_data')}}