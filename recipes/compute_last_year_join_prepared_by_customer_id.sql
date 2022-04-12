SELECT 
    "customer_id" AS "customer_id",
    MAX("ip_geopoint") AS "ip_geopoint_max",
    MIN("ip_city") AS "ip_city_min",
    string_agg( CAST("ip_region_hierarchy" AS TEXT), ',') AS "ip_region_hierarchy_concat",
    STDDEV(CAST(CAST("campaign" AS INTEGER) AS REAL)) AS "campaign_stddev",
    MIN("GDP_per_cap") AS "GDP_per_cap_min",
    COUNT(*) AS "count"
  FROM (
    SELECT 
        "customer_id" AS "customer_id",
        "ip" AS "ip",
        "ip_geopoint" AS "ip_geopoint",
        "ip_city" AS "ip_city",
        "ip_region_hierarchy" AS "ip_region_hierarchy",
        "ip_region" AS "ip_region",
        "ip_region_code" AS "ip_region_code",
        "ip_country_code" AS "ip_country_code",
        "ip_country" AS "ip_country",
        "Country" AS "Country",
        "pages_visited" AS "pages_visited",
        "campaign" AS "campaign",
        "GDP_per_cap" AS "GDP_per_cap",
        "birth" AS "birth",
        "birth_parsed" AS "birth_parsed",
        "since_birth_parsed_days" AS "since_birth_parsed_days",
        "price_first_item_purchased" AS "price_first_item_purchased",
        "gender" AS "gender",
        "revenue" AS "revenue"
      FROM "NBADEMO_last_year_join_prepared"
    ) "dku__beforegrouping"
  GROUP BY "customer_id"