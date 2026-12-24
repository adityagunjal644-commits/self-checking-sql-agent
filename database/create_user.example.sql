CREATE USER IF NOT EXISTS 'agent_reader'@'localhost' IDENTIFIED BY 'change_me';
GRANT SELECT ON sql_agent.* TO 'agent_reader'@'localhost';
