DROP TABLE IF EXISTS entry;

CREATE TABLE entry (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  message TEXT NOT NULL,
  created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO entry (name, message) VALUES
  ('Ada', 'First! The guestbook works.'),
  ('Grace', 'Signed from the seed data.');
