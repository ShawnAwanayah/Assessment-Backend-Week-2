SELECT e.experiment_id AS experiment_id,
sub.subject_id AS subject_id,
sp.species_name AS species_name,
e.experiment_date AS experiment_date,
et.type_name AS experiment_type,
ROUND(100*e.score/et.max_score,2) || '%' AS score
FROM experiment e 
JOIN subject sub
ON (e.subject_id = sub.subject_id)
JOIN species sp
ON (sub.species_id = sp.species_id)
JOIN experiment_type et
ON (e.experiment_type_id = et.experiment_type_id)
ORDER BY experiment_date DESC;