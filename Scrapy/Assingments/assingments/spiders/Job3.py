import scrapy
from assingments.items import AssignmentsItem

class PythonJobsGitHubSpider(scrapy.Spider):
    name = "Job3"
    allowed_domains = ["pythonjobs.github.io"]
    start_urls = ["https://pythonjobs.github.io/"]

    def parse(self, response):
        jobs = response.xpath('//*[@class="job_list"]/div')
        for job in jobs:
            job_url = job.xpath('.//a/@href').get()
            if job_url:
                yield response.follow(job_url, callback=self.parse_job)

    def parse_job(self, response):
        # Clean and join list items into a single string
        skills_list = response.xpath('//*[@class="body"]/ul/li/text()').getall()
        skills_clean = [s.strip().replace('\n', ' ').replace('\r', ' ') for s in skills_list if s.strip()]
        skills = '; '.join(skills_clean) if skills_clean else None

        yield {
            'Title': response.xpath('normalize-space(//*[@class="job"]/h1/text())').get(),
            'Location': response.xpath('normalize-space(//*[@class="head"]/div/span[2]/text())').get(),
            'Skills': skills,
            'Date_Jobpost': response.xpath('normalize-space(//*[@class="head"]/span[last()]/text()[last()])').get(),
            'Category': response.xpath('normalize-space(//*[@class="head"]/div/span/text())').get(),
        }
