CREATE TABLE economic_baseline(code TEXT PRIMARY KEY, content TEXT);
CREATE TABLE simulation_runs(id INTEGER PRIMARY KEY, session TEXT, request TEXT UNIQUE, question TEXT, report TEXT);
CREATE TABLE agent_reactions(session TEXT, request TEXT, content TEXT, UNIQUE(session,request));
CREATE TABLE policy_parameters(session TEXT, request TEXT, content TEXT, UNIQUE(session,request));
CREATE TABLE scenario_results(session TEXT, request TEXT, content TEXT, UNIQUE(session,request));
CREATE TABLE comparison_records(session TEXT, request TEXT, content TEXT, UNIQUE(session,request));