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