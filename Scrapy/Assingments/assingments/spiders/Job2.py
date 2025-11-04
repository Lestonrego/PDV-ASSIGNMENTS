import scrapy
from assingments.items import AssignmentsItem


class RemoteJobsSpider(scrapy.Spider):
    name = "Job2"
    allowed_domains = ["remote.co"]
    start_urls = ["https://remote.co/remote-jobs/developer?page=1"]

    custom_settings = {
        "DOWNLOAD_DELAY": 1,
        "USER_AGENT": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:144.0) Gecko/20100101 Firefox/144.0",
        
    }

    def parse(self, response):
        self.logger.info(f"Scraping page: {response.url}")

        job_blocks = response.css("div.sc-dKLbvK.cQurzx > div")
        if not job_blocks:
            self.logger.info("No more job listings found.")
            return

        for job in job_blocks:
            title = job.css("span.sc-fLdTid.hxOunA::text").get(default="Title unavailable").strip()
            company = job.css("h3::text").get(default="Company unavailable").strip()
            location = job.xpath(".//span[contains(text(), 'Remote')]/text()").get(default="Location unavailable").strip()
            details = [d.strip() for d in job.css("ul li::text").getall() if d.strip()]

            while len(details) < 4:
                details.append("Not Disclosed")

            yield {
                "Job Title": title,
                "Company": company,
                "Location": location,
                "Other Details": details[:4],
            }

        # pagination
        current_page = response.url.split("=")[-1]
        try:
            next_page_num = int(current_page) + 1
            next_page_url = f"https://remote.co/remote-jobs/developer?page={next_page_num}"
            self.logger.info(f"Next page found: {next_page_url}")
            yield scrapy.Request(next_page_url, callback=self.parse)
        except ValueError:
            self.logger.info("Pagination ended.")
