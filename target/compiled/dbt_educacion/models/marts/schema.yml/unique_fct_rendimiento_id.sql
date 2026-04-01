
    
    

select
    id as unique_field,
    count(*) as n_records

from "dev"."main"."fct_rendimiento"
where id is not null
group by id
having count(*) > 1


