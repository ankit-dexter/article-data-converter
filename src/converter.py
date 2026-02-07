import csv
import json
import logging
import os

from .utils import ensure_dir, generate_doc_id, checksum_text, now_utc
from .xml_writer import write_article_xml
from .parquet_writer import write_parquet

logger = logging.getLogger(__name__)

def convert(csv_path, config):
    shard_size = config["output"]["shard_size"]
    base_dir = config["output"]["base_dir"]

    logger.info(f"Starting conversion from {csv_path}")
    logger.info(f"Output base directory: {base_dir}")
    logger.info(f"Shard size: {shard_size}")

    xml_root = os.path.join(base_dir, "xml")
    jsonl_root = os.path.join(base_dir, "jsonl")
    parquet_root = os.path.join(base_dir, "parquet")

    ensure_dir(xml_root)
    ensure_dir(jsonl_root)
    ensure_dir(parquet_root)
    logger.debug(f"Created output directories: xml, jsonl, parquet")

    shard_idx = 0
    buffer = []
    jsonl_file = None

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for idx, row in enumerate(reader, start=1):
            if (idx - 1) % shard_size == 0:
                if buffer:
                    logger.info(f"Writing shard {shard_id} with {len(buffer)} articles to parquet")
                    write_parquet(buffer, parquet_root, shard_id)
                    buffer = []

                shard_idx += 1
                shard_id = f"part-{shard_idx:04d}"
                logger.info(f"Processing shard {shard_id}")

                ensure_dir(os.path.join(xml_root, shard_id))
                jsonl_file = open(
                    os.path.join(jsonl_root, f"{shard_id}.jsonl"),
                    "w",
                    encoding="utf-8"
                )

            topic = config["labels"][int(row["Class Index"])]

            article = {
                "doc_id": generate_doc_id(
                    config["dataset"]["name"],
                    config["dataset"]["split"],
                    idx
                ),
                "title": row["Title"].strip(),
                "body": row["Description"].strip(),
                "topic": topic,
                "source": config["dataset"]["source"],
                "language": "en",
                "checksum": checksum_text(row["Title"] + row["Description"]),
                "ingested_at": now_utc()
            }

            # ONE XML FILE PER ARTICLE
            write_article_xml(
                article,
                os.path.join(xml_root, shard_id, f"{article['doc_id']}.xml")
            )

            jsonl_file.write(json.dumps(article) + "\n")
            buffer.append(article)

            if idx % 100 == 0:
                logger.debug(f"Processed {idx} articles")

        if buffer:
            logger.info(f"Writing final shard {shard_id} with {len(buffer)} articles to parquet")
            write_parquet(buffer, parquet_root, shard_id)

        if jsonl_file:
            jsonl_file.close()
        
        logger.info(f"Conversion complete. Processed {idx} articles in {shard_idx} shards")
