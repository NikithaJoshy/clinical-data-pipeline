-- Readmission counts
SELECT readmitted, COUNT(*) AS patient_count
FROM diabetic_readmissions
GROUP BY readmitted;

-- Average hospital stay
SELECT age, AVG(time_in_hospital) AS avg_stay
FROM diabetic_readmissions
GROUP BY age
ORDER BY age;

-- Top medical specialties
SELECT medical_specialty, COUNT(*) AS total_patients
FROM diabetic_readmissions
GROUP BY medical_specialty
ORDER BY total_patients DESC
LIMIT 10;

-- Readmission by gender
SELECT gender, readmitted, COUNT(*) AS total
FROM diabetic_readmissions
GROUP BY gender, readmitted;