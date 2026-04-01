
    
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select pct_aprobacion
from "dev"."main"."fct_rendimiento"
where pct_aprobacion is null



  
  
      
    ) dbt_internal_test