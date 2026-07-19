
### EHR Data Pipeline
The EHR Data Pipeline automates the daily ingestion and processing of Electronic Health Records to keep your database up to date. 
The workflow functions as follows:
### Extraction: 
A script (extract1.py) generates a CSV file containing EHR data.
### Storage: 
The generated CSV file is saved to Google Cloud Storage.
### Transformation & Loading: 
Cloud DataFusion retrieves the file from storage, performs the necessary data transformations, and loads the processed records into a BigQuery database.
### Orchestration: 
The entire pipeline is managed and scheduled by Cloud Composer (Apache Airflow) to run daily at 10 AM UTC.
### Tool Descriptions
### Google Cloud Storage (GCS): 
A scalable, fully managed object storage service used for storing and retrieving unstructured data.
### Cloud DataFusion: 
A managed data integration service that enables users to build and manage ETL/ELT pipelines through a graphical interface.
### BigQuery: 
A fully managed, serverless enterprise data warehouse that allows for high-speed analysis of large datasets.
### Cloud Composer (Apache Airflow): 
A managed workflow orchestration service that allows you to author, schedule, and monitor pipelines.


### Block Diagram ###



<img width="1024" height="1024" alt="image_af3f37dc" src="https://github.com/user-attachments/assets/250060e4-3358-4b25-b36b-28f43a1c9fa3" />





















