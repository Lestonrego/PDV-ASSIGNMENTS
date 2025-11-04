# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class AssignmentsItem(scrapy.Item):
  
    Job_name = scrapy.Field()
    Location = scrapy.Field()
    Skills = scrapy.Field()
    Date_Jobpost = scrapy.Field()
    Category = scrapy.Field()

  
    Job_Title = scrapy.Field()
    Company = scrapy.Field()
    Other_Details = scrapy.Field()

 
    Title = scrapy.Field()
