SELECT et.type_name AS type_name, sp.species_name, ROUND(AVG(e.score),1) AS average_score
FROM subject sub
JOIN species sp
ON (sub.species_id = sp.species_id)
JOIN experiment e
ON (e.subject_id = sub.subject_id)
JOIN experiment_type et
ON (e.experiment_type_id = et.experiment_type_id)
GROUP BY type_name, species_name
HAVING AVG(e.score) > 5
ORDER BY average_score DESC;