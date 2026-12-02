rows = LOAD '/work/encounters.tsv' USING PigStorage('\t')
  AS (eid:chararray, patient:chararray, age:chararray,
      stay:int, readmitted:chararray, specialty:chararray);
groups = GROUP rows BY readmitted;
totals = FOREACH groups GENERATE group AS label, COUNT(rows) AS encounters;
ordered = ORDER totals BY label;
DESCRIBE groups;
DUMP ordered;
