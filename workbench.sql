-- Detect repeated badge art
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.medals (id TEXT PRIMARY KEY, design TEXT, edition TEXT);

INSERT INTO unishop.medals VALUES ('First', 'Star', 'Early'), ('Second', 'Star', 'Late'), ('Third', 'Moon', 'Late');

SELECT id, design, edition
FROM unishop.medals
ORDER BY id;

SELECT design, COUNT(*) AS copies
FROM unishop.medals
GROUP BY design HAVING COUNT(*) > 1;
