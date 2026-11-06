SELECT sub.subject_id AS subject_id,
sub.subject_name AS subject_name,
sp.species_name AS species_name,
TO_CHAR(sub.date_of_birth, 'YYYY-MM') AS date_of_birth
FROM subject sub
JOIN species sp
ON (sub.species_id = sp.species_id)
ORDER BY sub.date_of_birth DESC;