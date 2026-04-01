
  
  create view "dev"."main"."fct_rendimiento__dbt_tmp" as (
    with estudiantes as (
    select * from "dev"."main"."stg_estudiantes"
),

resumen as (
    select * from "dev"."main"."int_rendimiento_por_carrera"
),

final as (
    select
        e.id,
        e.nombre,
        e.carrera,
        e.sede,
        e.nota_final,
        e.estado,
        r.nota_promedio         as promedio_carrera_sede,
        r.total_estudiantes,
        r.total_aprobados,
        round(
            r.total_aprobados * 100.0
            / r.total_estudiantes, 1
        )                       as pct_aprobacion
    from estudiantes e
    left join resumen r
        on e.carrera = r.carrera
        and e.sede   = r.sede
)

select * from final
  );
