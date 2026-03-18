from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count

def run_spark_lab():
    # Initialize Session
    spark = SparkSession.builder \
        .appName("SparkLearningLab") \
        .master("local[*]") \
        .getOrCreate()

    # Create dummy data directly in Spark
    data = [
        ("Laptop", "Electronics", 1200, "NY"),
        ("Phone", "Electronics", 800, "NY"),
        ("Tablet", "Electronics", 500, "CHI"),
        ("Desk", "Furniture", 300, "CHI"),
        ("Chair", "Furniture", 100, "NY")
    ]
    columns = ["product", "category", "price", "city"]
    
    df = spark.createDataFrame(data, schema=columns)

    print("--- Original DataFrame ---")
    df.show()

    # Transformation 1: Filtering
    electronics_df = df.filter(col("category") == "Electronics")

    # Transformation 2: Aggregation
    report_df = df.groupBy("city").agg(
        avg("price").alias("average_price"),
        count("product").alias("product_count")
    )

    print("--- City-wise Aggregation Report ---")
    report_df.show()

    # Note: Spark uses 'Lazy Evaluation'. 
    # The calculations above only happen when .show() is called!

    spark.stop()

if __name__ == "__main__":
    run_spark_lab()
