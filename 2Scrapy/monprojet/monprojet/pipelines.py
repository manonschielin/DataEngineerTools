import pymongo
from scrapy.exceptions import DropItem


class TextPipeline:

    def process_item(self, item, spider):

        if not item.get("title"):
            raise DropItem("Missing title")

        item["title"] = " ".join(item["title"].split())

        if item.get("description"):
            item["description"] = " ".join(
                item["description"].split()
            )

        return item


class MongoPipeline:

    collection_name = "articles"

    def open_spider(self, spider):
        self.client = pymongo.MongoClient()
        self.db = self.client["wikimedia"]

    def close_spider(self, spider):
        self.client.close()

    def process_item(self, item, spider):

        # Remplace l'article s'il existe, sinon l'ajoute
        self.db[self.collection_name].replace_one(
            {"url": item["url"]},
            dict(item),
            upsert=True
        )

        return item
