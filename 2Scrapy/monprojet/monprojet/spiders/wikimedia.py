import scrapy

from ..items import ArticleItem

class WikimediaSpider(scrapy.Spider):

    name = "wikimedia"
    allowed_domains = ["diff.wikimedia.org"]
    start_urls = ["https://diff.wikimedia.org/"]

    def parse(self, response):

        categories = {}

        for category in response.css('a[href*="/category/"]'):
            name = category.xpath("normalize-space(.)").get()
            url = response.urljoin(category.attrib["href"])

            if name:
                categories[name] = url

        for name, url in categories.items():
            yield response.follow(
                url,
                callback=self.parse_category,
                cb_kwargs={"category": name}
            )

    def parse_category(self, response, category):

        for article in response.css("article.grid-post")[:3]:

            title = article.css("h3.entry-title a::text").get()
            url = article.css("h3.entry-title a::attr(href)").get()

            image = article.css(
                ".home-thumbnail::attr(style)"
            ).re_first(r"background-image:\s*url\(([^)]+)\)")

            if url and title:
                yield response.follow(
                    url,
                    callback=self.parse_article,
                    cb_kwargs={
                        "title": title,
                        "image": image,
                        "category": category
                    }
                )

    def parse_article(self, response, title, image, category):

        description = response.css(
            'meta[property="og:description"]::attr(content)'
        ).get()

        if not description:
            description = response.css(
                ".entry-content p"
            ).xpath("normalize-space(.)").get()

        yield ArticleItem(
            title=title,
            image=image,
            description=description,
            url=response.url,
            category=category
        )