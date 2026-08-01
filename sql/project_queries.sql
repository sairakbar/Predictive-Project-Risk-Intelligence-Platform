-- ==========================================
-- Predictive Project Risk Intelligence Platform
-- Business Analysis Queries
-- ==========================================

-- 1. Number of projects by region
SELECT
    Region,
    COUNT(*) AS TotalProjects
FROM Projects
GROUP BY Region
ORDER BY TotalProjects DESC;


-- 2. Average project budget by type
SELECT
    ProjectType,
    AVG(Budget) AS AverageBudget
FROM Projects
GROUP BY ProjectType;


-- 3. Average risk score by region
SELECT
    Region,
    AVG(RiskScore) AS AverageRiskScore
FROM Projects
GROUP BY Region
ORDER BY AverageRiskScore DESC;


-- 4. Highest-risk contractors
SELECT
    Contractor,
    AVG(RiskScore) AS AverageRiskScore
FROM Projects
GROUP BY Contractor
ORDER BY AverageRiskScore DESC;


-- 5. Average delay probability
SELECT
    AVG(DelayProbability) AS AverageDelayProbability
FROM Projects;


-- 6. Average cost overrun probability
SELECT
    AVG(CostOverrunProbability) AS AverageCostOverrunProbability
FROM Projects;


-- 7. Top 10 highest-risk projects
SELECT
    ProjectID,
    ProjectType,
    Region,
    RiskScore
FROM Projects
ORDER BY RiskScore DESC
LIMIT 10;


-- 8. Average budget by risk category
SELECT
    RiskCategory,
    AVG(Budget) AS AverageBudget
FROM Projects
GROUP BY RiskCategory;