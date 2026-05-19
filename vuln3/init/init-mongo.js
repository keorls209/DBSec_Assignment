db = db.getSiblingDB('auth_db');

db.createCollection('users');

db.users.insertMany([
  {
    "username": "admin",
    "password": "SuperSecretComplexPasswordThatNobodyCanGuess_987654321",
    "role": "administrator",
    "flag": "FLAG{nosql_operator_bypass_successful_2026}"
  },
  {
    "username": "user1",
    "password": "password123",
    "role": "user"
  }
]);