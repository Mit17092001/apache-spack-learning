from pyspark.sql import SparkSession
from pyspark.sql.functions import col, upper, when

def process_data():
    # 1. Initialize Spark Session
    spark = SparkSession.builder \
        .appName("DataEngineeringLab") \
        .getOrCreate()

    print("Spark Session Started...")

    # 2. Extract: Read the CSV data
    input_path = "data/raw_sales.csv"
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    
    print("Raw Data Schema:")
    df.printSchema()

    # 3. Transform: 
    # - Make product name uppercase
    # - Add a 'category' column based on amount
    # - Filter out small transactions (e.g., < 100)
    transformed_df = df.withColumn("product", upper(col("product"))) \
                       .withColumn("category", when(col("amount") > 1000, "Premium").otherwise("Standard")) \
                       .filter(col("amount") > 100)

    print("Transformed Data Preview:")
    transformed_df.show(5)

    # 4. Load: Write to Parquet (Optimized format for Data Lakes)
    output_path = "data/processed_sales"
    transformed_df.write.mode("overwrite").parquet(output_path)
    
    print(f"Data successfully transformed and saved to {output_path}")
    spark.stop()

if __name__ == "__main__":
    process_data()
