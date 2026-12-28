import scrapy


class QuotesSpider(scrapy.Spider):

    name = "citations"
    start_urls = ["https://quotes.toscrape.com/"]

    def parse(self, response):
        for cit in response.xpath('//div[@class="quote"]'):

            text = cit.xpath('span[@class="text"]/text()').get()
            author = cit.xpath('span/small[@class="author"]/text()').get()

            if author == "Albert Einstein":
                yield {
                    "text": text.strip("“”"),
                    "author": author
                }