# Vulnerability 2: Time-Based Blind SQL Injection

## Objective
Identify the SQL Injection vulnerability in the web application's search feature and extract the hidden flag from the database.

## Step-by-Step Walkthrough

### 1. Identify the Injection Point
The application features a search bar for products. If we search for a valid item like `Laptop`, it returns the product. However, the application does not display any database errors, making it a "Blind" scenario.

We can verify the existence of a Time-Based Blind SQL Injection by forcing the database to pause its execution. Inject the following payload into the search bar:

```sql
Laptop%' AND SLEEP(5) AND '%'='
```

**Observation:** The application takes exactly 5 seconds to load, confirming that our injected `SLEEP(5)` command was executed by the backend MySQL database. Note: We used "Laptop" to ensure the first condition is True, bypassing the database's short-circuit evaluation.

### 2. Automated Exploitation
Since extracting data manually via time delays is impractical, we use an automated Python script (`exploit.py`). The script operates in two phases:

1. **Information Gathering:** It queries the `information_schema` to find the hidden table name and the column name by asking boolean questions (e.g., "Is the first letter of the table 'h'? If yes, sleep for 2 seconds").
2. **Data Extraction:** Once the table (`hidden_flags`) and column (`flag_value`) are identified, it extracts the flag character by character.

### 3. Execution
Run the provided solve script from your terminal:

```bash
python exploit.py
```

### 4. The Flag
Allow the script a few minutes to complete its time-based extraction. Once finished, it will output the final flag:

`FLAG{VulnZ0n_B1ind_SQLi_M4st3r_L1k3}`