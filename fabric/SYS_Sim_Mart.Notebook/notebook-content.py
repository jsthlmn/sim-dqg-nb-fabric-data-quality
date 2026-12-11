# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {
# META     "lakehouse": {
# META       "default_lakehouse": "6f073f4d-eec8-430b-8396-1eca213c503d",
# META       "default_lakehouse_name": "SILVER_LH_DATAGOVERNANCE",
# META       "default_lakehouse_workspace_id": "ccec8a61-c506-4113-a16c-bebdfa934d9b",
# META       "known_lakehouses": [
# META         {
# META           "id": "6f073f4d-eec8-430b-8396-1eca213c503d"
# META         }
# META       ]
# META     }
# META   }
# META }

# CELL ********************

# SYS_Sim_Mart - build mart table from DATAGOVERNANCE into METADATAMART
SOURCE_TABLE = "SIM_PROD_WS_P_DATAGOVERNANCE.SILVER_LH_DATAGOVERNANCE.dbo.SimBackfill"
TARGET_TABLE = "SIM_PROD_WS_P_DATAGOVERNANCE.SILVER_LH_METADATAMART.dbo.SimMart"
df = spark.read.table(SOURCE_TABLE)
df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(TARGET_TABLE)
print(f"{SOURCE_TABLE} -> {TARGET_TABLE} : {df.count()} rows")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
