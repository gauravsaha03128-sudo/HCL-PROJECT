-- Q1. Ticket volume by status
SELECT s.status_name, COUNT(*) AS ticket_count
FROM fact_tickets f JOIN dim_status s USING(status_id)
GROUP BY s.status_name ORDER BY ticket_count DESC;

-- Q2. Monthly ticket trend
SELECT d.year, d.month, d.month_name, COUNT(*) AS ticket_count
FROM fact_tickets f JOIN dim_date d ON f.created_date_id=d.date_id
GROUP BY d.year,d.month,d.month_name ORDER BY d.year,d.month;

-- Q3. Average resolution time by category
SELECT c.category_name, ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours
FROM fact_tickets f JOIN dim_category c USING(category_id)
WHERE f.resolution_hours IS NOT NULL
GROUP BY c.category_name ORDER BY avg_resolution_hours;

-- Q4. Ticket volume by region
SELECT r.region_name, COUNT(*) AS ticket_count
FROM fact_tickets f JOIN dim_region r USING(region_id)
GROUP BY r.region_name ORDER BY ticket_count DESC;

-- Q5. Priority and resolution performance
SELECT p.priority_name, COUNT(*) AS tickets,
       ROUND(AVG(f.resolution_hours),2) AS avg_resolution_hours
FROM fact_tickets f JOIN dim_priority p USING(priority_id)
GROUP BY p.priority_name ORDER BY tickets DESC;

-- Q6. Satisfaction by category
SELECT c.category_name, ROUND(AVG(f.satisfaction_score),2) AS avg_satisfaction
FROM fact_tickets f JOIN dim_category c USING(category_id)
WHERE f.satisfaction_score IS NOT NULL
GROUP BY c.category_name ORDER BY avg_satisfaction DESC;

-- Q7. Agent workload and resolved tickets
SELECT a.agent_name, COUNT(*) AS assigned_tickets,
       SUM(CASE WHEN s.status_name IN ('Resolved','Closed') THEN 1 ELSE 0 END) AS resolved_or_closed
FROM fact_tickets f
JOIN dim_agent a USING(agent_id)
JOIN dim_status s USING(status_id)
GROUP BY a.agent_name ORDER BY assigned_tickets DESC;

-- Q8. Illustrative priority-based SLA outcome for completed tickets only
SELECT p.priority_name,
       COUNT(*) AS completed_tickets_with_duration,
       SUM(CASE
           WHEN f.resolution_hours <= CASE p.priority_name
               WHEN 'Critical' THEN 4
               WHEN 'High' THEN 8
               WHEN 'Medium' THEN 24
               WHEN 'Low' THEN 48
           END THEN 1 ELSE 0 END) AS sla_met,
       SUM(CASE
           WHEN f.resolution_hours > CASE p.priority_name
               WHEN 'Critical' THEN 4
               WHEN 'High' THEN 8
               WHEN 'Medium' THEN 24
               WHEN 'Low' THEN 48
           END THEN 1 ELSE 0 END) AS sla_breached
FROM fact_tickets f
JOIN dim_priority p USING(priority_id)
JOIN dim_status s USING(status_id)
WHERE s.status_name IN ('Resolved','Closed')
  AND f.resolution_hours IS NOT NULL
GROUP BY p.priority_name
ORDER BY CASE p.priority_name
    WHEN 'Critical' THEN 1 WHEN 'High' THEN 2
    WHEN 'Medium' THEN 3 ELSE 4 END;
