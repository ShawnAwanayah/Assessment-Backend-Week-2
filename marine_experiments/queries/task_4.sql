SELECT sp.species_name AS species_name, e.experiment_id AS experiment_id, sp.is_predator AS is_predator,
CASE WHEN sp.is_predator THEN e.score * 1.2 ELSE e.score END AS score
FROM experiment e
JOIN subject sub
ON (e.subject_id = sub.subject_id)
JOIN species sp
ON (sub.species_id = sp.species_id)
ORDER BY score DESC;