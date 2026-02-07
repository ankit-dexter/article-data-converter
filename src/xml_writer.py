def write_article_xml(article, output_path):
    xml = f"""<article>
  <doc_id>{article['doc_id']}</doc_id>
  <source>{article['source']}</source>
  <published_at></published_at>
  <title>{article['title']}</title>
  <body>{article['body']}</body>
  <language>en</language>
  <labels>
    <topic>{article['topic']}</topic>
  </labels>
  <ingested_at>{article['ingested_at']}</ingested_at>
</article>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(xml)
