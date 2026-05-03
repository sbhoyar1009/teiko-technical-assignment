import sqlite3
import csv

# Database file
DB_FILE = 'cell_counts.db'

# Create database and table
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

# Create table
cursor.execute('''
CREATE TABLE IF NOT EXISTS samples (
    project TEXT,
    subject TEXT,
    condition TEXT,
    age INTEGER,
    sex TEXT,
    treatment TEXT,
    response TEXT,
    sample TEXT PRIMARY KEY,
    sample_type TEXT,
    time_from_treatment_start INTEGER,
    b_cell INTEGER,
    cd8_t_cell INTEGER,
    cd4_t_cell INTEGER,
    nk_cell INTEGER,
    monocyte INTEGER
)
''')

# Load data from CSV
with open('cell-count.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute('''
        INSERT OR REPLACE INTO samples (
            project, subject, condition, age, sex, treatment, response, sample, sample_type,
            time_from_treatment_start, b_cell, cd8_t_cell, cd4_t_cell, nk_cell, monocyte
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            row['project'], row['subject'], row['condition'], int(row['age']), row['sex'],
            row['treatment'], row['response'], row['sample'], row['sample_type'],
            int(row['time_from_treatment_start']), int(row['b_cell']), int(row['cd8_t_cell']),
            int(row['cd4_t_cell']), int(row['nk_cell']), int(row['monocyte'])
        ))

conn.commit()
conn.close()

print("Database created and data loaded successfully.")