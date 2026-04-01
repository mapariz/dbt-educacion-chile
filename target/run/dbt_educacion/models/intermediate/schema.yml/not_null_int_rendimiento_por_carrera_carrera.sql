
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select carrera
from "dev"."main"."int_rendimiento_por_carrera"
where carrera is null



  
  
      
    ) dbt_internal_test