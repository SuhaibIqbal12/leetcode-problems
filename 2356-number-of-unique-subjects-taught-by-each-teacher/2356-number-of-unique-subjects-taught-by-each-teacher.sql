# Write your MySQL query statement below

select teacher_id, count(subject_id) as cnt from (select distinct teacher_id, subject_id from teacher) as ans
group by teacher_id