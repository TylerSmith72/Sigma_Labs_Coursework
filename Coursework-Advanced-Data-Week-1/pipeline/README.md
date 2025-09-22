# Pipeline

## Extract

*Description*

### Setup & Installation

- Create a Python virtual environment
- Activate the environment
- Install the requirements.txt
- Create an `.env` with your details
    ```
    AWS_ACCESS_KEY=<YOUR_ACCESS_KEY>
    AWS_SECRET_KEY=<YOUR_SECRET_KEY>
    ```

### Development

Run this command to extract the information from the S3
```python
python extract.py
```
<br>

Run this command to extract the information from the S3, combine the data and upload it to a database
```python
python pipeline.py <bucket_name>
```
<br>

You can also specify the number of rows to insert into the database and whether or not you want to log to a file
```python
python pipeline.py <bucket_name> <row_count> <log_file>
```
<br>

bucket_name (string, required) <br>
row_count (int, default = all_rows)<br>
log_file (bool, default = False)