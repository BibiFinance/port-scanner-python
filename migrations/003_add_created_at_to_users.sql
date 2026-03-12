-- UP
ALTER TABLE users ADD COLUMN created_at TEXT DEFAULT CURRENT_TIMESTAMP;

-- DOWN
-- Note : SQLite ne supporte pas facilement le "DROP COLUMN" sur les anciennes versions, 
-- mais on peut laisser le bloc vide ou recréer la table si nécessaire.
-- Pour cet exercice, on peut simplement mettre :
SELECT 1;