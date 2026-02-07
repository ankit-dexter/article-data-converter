import pyarrow as pa
import pyarrow.parquet as pq
import os

def write_parquet(records, output_dir, shard_id):
    table = pa.Table.from_pylist(records)
    path = os.path.join(output_dir, f"{shard_id}.parquet")
    pq.write_table(table, path)
