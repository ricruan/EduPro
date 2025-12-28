from Client.qwenClient import QwenClient
from db.reportDb import DailyReportDB
from service.emailService import EmailService


class ReportService:

    analysis_prompt = '''
    ## 目标
    你负责对当日所有员工的日报进行总结梳理并生成一篇报告，报告将用于给领导查阅
    
    ## 规则
    - 报告内容使用HTML格式生成
    
    ## 梳理步骤
    - 简单总结每位员工的当日工作内容
    - 对一些指标或数值描述进行汇总
    - 对员工进行简单的对比
    - 整体性总结
    '''

    def __init__(self):
        self.db = DailyReportDB()
        self.qwen = QwenClient()



    def analysis_report(self) -> str:
        """
        分析日报
        :return: 日报内容
        """
        reports = self.db.search_all()
        analysis_result = self.qwen.llm(messages=[
                {"role": "system",
                 "content": ReportService.analysis_prompt},
                {"role": "user", "content": f'这是今天的员工日报： {reports}'},
            ])['choices'][0]['message']['content']
        EmailService().send_emails_ric(subject='工作日报汇总',email_content=analysis_result,is_html=True)
        return analysis_result





if __name__ == '__main__':
    service = ReportService()
    result = service.analysis_report()
    print(result)
