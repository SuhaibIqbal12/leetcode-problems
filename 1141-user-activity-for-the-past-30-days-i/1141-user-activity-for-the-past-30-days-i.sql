# Write your MySQL query statement below
select activity_date as day,count(user_id) as active_users from
(
select distinct user_id,activity_date from activity
where activity_type in ('open_session', 'end_session', 'scroll_down', 'send_message')
and activity_date>date_sub('2019-07-27',interval 30 day) and activity_date<='2019-07-27'
) as ans 
group by activity_date