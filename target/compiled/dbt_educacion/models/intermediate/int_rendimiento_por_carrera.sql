with base as (
    select * from "dev"."main"."stg_estudiantes"
),

agregado as (
    select
        carrera,
        sede,
        count(*)                        as total_estudiantes,
        round(avg(nota_final), 2)       as nota_promedio,
        sum(case when estado = 'aprobado'
            then 1 else 0 end)          as total_aprobados,
        sum(case when estado = 'reprobado'
            then 1 else 0 end)          as total_reprobados
    from base
    group by carrera, sede
)

select * from agregado