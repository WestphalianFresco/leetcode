-- LeetCode 185. Department Top Three Salaries
-- Inner query: join Department to get the department name, then rank each
-- employee inside their own department by salary, highest first.
-- DENSE_RANK gives tied salaries the same rank and does not skip numbers,
-- so "top three unique salaries" is just rnk <= 3.
-- The outer query is needed because WHERE runs before the rank is computed.
-- To submit: copy the whole query.

SELECT Department, Employee, Salary
FROM (
SELECT  d.name AS Department, e.name AS Employee, Salary,
    DENSE_RANK() OVER (PARTITION BY departmentId ORDER BY SALARY DESC) AS rnk
FROM Employee e
JOIN Department d ON e.departmentId = d.id
) t
WHERE rnk <= 3
;
