-- All of the queries requested by The Movies DB
SELECT M.title AS movie_title, ARRAY_AGG(G.genre_name) AS genre_list
FROM movie AS M
JOIN movie_genres AS MG
    ON M.id = MG.movie_id
JOIN genre AS G
    ON G.id = MG.genre_id
GROUP BY M.title
LIMIT 5;

SELECT C.country_name, COUNT(M.title)
FROM movie AS M
JOIN country AS C
    ON M.country_id = C.id
GROUP BY C.country_name
LIMIT 5;

SELECT M.title, L.language_name
FROM movie AS M
JOIN language AS L
    ON M.language_id = L.id
LIMIT 5;

SELECT M.title, M.budget
FROM movie AS M
WHERE M.budget > 50000000
ORDER BY M.budget DESC
limit 5;

SELECT M.movie_status, AVG(M.score)
FROM movie AS M
GROUP BY M.movie_status;

SELECT C.country_name, MAX(M.revenue) AS max_revenue
FROM movie AS M
JOIN country AS C
    ON M.country_id = C.id
GROUP BY C.country_name
LIMIT 5;

SELECT G.genre_name, AVG(M.score) AS avg_score
FROM movie AS M
JOIN movie_genres AS MG
    ON M.id = MG.movie_id
JOIN genre AS G
    ON MG.genre_id = G.id
GROUP BY G.genre_name
HAVING COUNT(MG.genre_id) > 5
LIMIT 5;

-- Skipped 'find all movies released within the last 3 years and score > 80'

SELECT L.language_name, SUM(M.score) AS total_movie_score, COUNT(M.*) AS movie_count
FROM movie AS M
JOIN language AS L
    ON M.language_id = L.id
GROUP BY L.language_name
LIMIT 5;