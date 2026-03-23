### Merchant Data Schema
To identify merchants at risk of deinstalling, I track the following key metrics:

| Field Name | Description | Logic |
| :--- | :--- | :--- |
| Merchant_ID | Unique Identifier | Primary Key |
| Days_Since_Last_Trans | Inactivity Tracker | Flag if > 14 days |
| Support_Ticket_Count | Technical Health | Flag if > 3 tickets/month |
| Rehab_Status | Outreach Phase | Pending, Active, Recovered |
