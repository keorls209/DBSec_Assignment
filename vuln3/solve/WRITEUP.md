# Lab Report: NoSQL Injection Authentication Bypass (vuln3)

## 1. Target Flag Captured

`FLAG{nosql_operator_bypass_successful_2026}`

## 2. Vulnerability Description

The vulnerability is located in the login validation logic within `vuln3/src/app.py`. The application receives user-supplied login credentials via a JSON request payload (`request.json`) and directly processes the `username` and `password` variables into a MongoDB database execution filter: `db.users.find_one(query)`.

Because the application does not enforce strict data type constraints or sanitize the input to ensure it is a simple string type, an attacker can substitute a primitive text string with a structured MongoDB query operator dictionary object.

## 3. Exploit Mechanism

Our exploit script bypasses authentication entirely by targeting the application's login endpoint (`/api/login`) using the following crafted JSON payload:

```json
{
  "username": "admin",
  "password": { "$gt": "" }
}
```
