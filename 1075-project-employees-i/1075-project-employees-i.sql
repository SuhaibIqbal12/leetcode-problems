# Write your MySQL query statement below

select project_id, round(avg(experience_years),2) as average_years
from project as pi
left join employee as ei
on pi.employee_id=ei.employee_id
group by project_id