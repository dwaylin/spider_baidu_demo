# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class BaiduDemoPipeline:
    def open_spider(self, spider):
        self.file = open('hot_search_results.txt', 'w', encoding='utf-8')

    def close_spider(self, spider):
        self.file.close()
        
    def process_item(self, item, spider):
        line = f"热搜第{item['rank']}名: {item['title']}\n"
        self.file.write(line)
        return item
