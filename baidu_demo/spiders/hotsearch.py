import scrapy

from baidu_demo.items import BaiduDemoItem


class HotsearchSpider(scrapy.Spider):
    name = "hotsearch"
    allowed_domains = ["top.baidu.com"]
    # 热搜榜单的地址
    start_urls = ["https://top.baidu.com/board?tab=realtime"]

    def parse(self, response):
        # 所有的热搜条目容器，定位含有标题的 div
        items = response.css('.category-wrap_iQLoo')

        for i, node in enumerate(items):
            item = BaiduDemoItem()
            
            # 提取排名，直接用循环的索引 i+1
            item['rank'] = i + 1
            
            # 提取标题，CSS 选择器定位 div 内部带有类名的文本
            title = node.css('.c-single-text-ellipsis::text').get()
            
            if title:
                item['title'] = title.strip()
                yield item
