import s3fs
import pyarrow.parquet as pq

fs = s3fs.S3FileSystem()

files = fs.ls('aqr-lab-curated-034501260759/curated/alt_data_enriched/')
print("Files found:", files)

# Read schema from first parquet file
parquet_file = [f for f in files if f.endswith('.parquet')][0]
with fs.open(parquet_file) as f:
    schema = pq.read_schema(f)

type_map = {
    'int32': 'INTEGER',
    'int64': 'BIGINT',
    'float': 'REAL',
    'double': 'FLOAT8',
    'bool': 'BOOLEAN',
    'string': 'VARCHAR(65535)',
    'large_string': 'VARCHAR(65535)',
    'timestamp[us]': 'TIMESTAMP',
    'timestamp[ms]': 'TIMESTAMP',
    'date32[day]': 'DATE',
}

print("\n-- Redshift DDL:")
print("CREATE TABLE public.alt_data_enriched (")
for i, field in enumerate(schema):
    arrow_type = str(field.type)
    rs_type = type_map.get(arrow_type, f'VARCHAR(65535)  -- was: {arrow_type}')
    comma = ',' if i < len(schema) - 1 else ''
    print(f"  {field.name}  {rs_type}{comma}")
print(");")
