# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html

from itemadapter import ItemAdapter
import sqlite3


class AssignmentsPipeline:
    def __init__(self):
        self.create_connection()
        self.create_table()

    def create_connection(self):
        self.connection = sqlite3.connect('Assignments.db')
        self.cursor = self.connection.cursor()

    def create_table(self):
        # Create one unified table for all job spiders
        self.cursor.execute("""DROP TABLE IF EXISTS assignments""")
        self.cursor.execute("""
            CREATE TABLE assignments(
                Job_name TEXT,
                Job_Title TEXT,
                Title TEXT,
                Company TEXT,
                Location TEXT,
                Skills TEXT,
                Other_Details TEXT,
                Date_Jobpost TEXT,
                Category TEXT
            )
        """)
        self.connection.commit()

    def insert_data(self, item):
        adapter = ItemAdapter(item)

        self.cursor.execute("""
            INSERT INTO assignments(
                Job_name, Job_Title, Title, Company,
                Location, Skills, Other_Details,
                Date_Jobpost, Category
            ) VALUES (?,?,?,?,?,?,?,?,?)
        """, (
            adapter.get('Job_name'),
            adapter.get('Job_Title'),
            adapter.get('Title'),
            adapter.get('Company'),
            adapter.get('Location'),
            str(adapter.get('Skills')) if adapter.get('Skills') else None,
            str(adapter.get('Other_Details')) if adapter.get('Other_Details') else None,
            adapter.get('Date_Jobpost'),
            adapter.get('Category')
        ))

        self.connection.commit()

    def process_item(self, item, spider):
        self.insert_data(item)
        return item
