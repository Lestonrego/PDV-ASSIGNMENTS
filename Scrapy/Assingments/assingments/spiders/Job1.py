import scrapy
from assingments.items import AssignmentsItem

class PythonOrgSpider(scrapy.Spider):
    name = "Job1"
    #allowed_domains = ["python.org"]
    start_urls = ["https://www.python.org/jobs/"]

    def parse(self, response):
        jobs = response.xpath('//*[@class="list-recent-jobs list-row-container menu"]/li')
        for job in jobs:
            job_url = job.xpath('.//*[@class="listing-company-name"]/a/@href').get()
            if job_url:
                yield response.follow(job_url, callback=self.parse_job)

        next_page = response.xpath('//*[@class="pagination menu"]/li[@class="next"]/a/@href').get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_job(self, response):
        yield {
            'Job_name': response.xpath('normalize-space(//*[@class="company-name"][1]/text())').get(),
            'Location': response.xpath('//*[@class="listing-location"]/a/text()').get(),
            'Skills': response.xpath('//*[@class="listing-job-type"]/a/text()').getall(),
            'Date_Jobpost': response.xpath('//*[@class="listing-posted"]/time/text()').get(),
            'Category': response.xpath('//*[@class="listing-company-category"]/a/text()').get(),
        }
