
  
  create view "dev"."main"."stg_estudiantes__dbt_tmp" as (
    with source as (
    select * from "dev"."main"."estudiantes"
),

limpio as (
    select
        id,
        nombre,
        carrera,
        sede,
        nota_final,
        anno,
        case
            when nota_final >= 4.0 then 'aprobado'
            else 'reprobado'
        end as estado
    from source
)

select * from limpio
  );
