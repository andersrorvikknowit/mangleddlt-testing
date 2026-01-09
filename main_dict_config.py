from OptionalMangledDLTContext import OptionalMangledDLTContext
from pyspark.sql import SparkSession


def main():
    config = {
        "host": "yourhost",
        "token": "yourtoken",
        "warehouse_id": "yoursqlwarehouseid",
        "cache_enabled": True,
        "cache_ttl": 600
    }

    with OptionalMangledDLTContext(config):
        spark = SparkSession.builder \
            .appName("LocalDev") \
            .getOrCreate()

        # Now you can read from Unity Catalog!
        df = spark.read.table("samples.nyctaxi.trips")
        df.show()


if __name__ == "__main__":
    main()
