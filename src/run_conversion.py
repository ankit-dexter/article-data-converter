import yaml
from .converter import convert

with open("ag_news.yaml") as f:
    config = yaml.safe_load(f)

convert(config["input"]["csv_path"], config)
