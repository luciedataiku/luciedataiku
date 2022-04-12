SELECT 
    "web_last_year_sql"."customer_id" AS "customer_id",
    "web_last_year_sql"."ip" AS "ip",
    "web_last_year_sql"."Country" AS "Country",
    "web_last_year_sql"."pages_visited" AS "pages_visited",
    "web_last_year_sql"."campaign" AS "campaign",
    "web_last_year_sql"."GDP_per_cap" AS "GDP_per_cap",
    "crm_last_year_sql"."birth" AS "birth",
    "crm_last_year_sql"."price_first_item_purchased" AS "price_first_item_purchased",
    "crm_last_year_sql"."gender" AS "gender",
    "crm_last_year_sql"."revenue" AS "revenue"
  FROM "SEDEMO"."MIKEW"."CLV_WEB_LAST_YEAR_SQL" "web_last_year_sql"
  LEFT JOIN "SEDEMO"."MIKEW"."CLV_CRM_LAST_YEAR_SQL" "crm_last_year_sql"
    ON "web_last_year_sql"."customer_id" = "crm_last_year_sql"."customer_id"
