from datetime import datetime, date
from typing import Optional, List

from pydantic import BaseModel, Field

from Client.mysqlClient import MySQLClient, QueryBuilder


class ReportModel(BaseModel):
    id: int = Field(..., description="主键，自增ID")
    title: Optional[str] = Field(..., description="报告标题")
    description: Optional[str] = Field(..., description="报告描述")
    content: Optional[str] = Field(..., description="报告正文内容")
    create_by: Optional[str] = Field(..., description="创建人")
    create_time: datetime = Field(..., description="创建时间")
    carbon_copy: Optional[str] = Field(..., description="抄送人列表")



class DailyReportDB:
    table = 'daily_report'

    def __init__(self, db = None):
        if not db:
            self.db = MySQLClient()



    def search_all(self) -> List[ReportModel]:
        sql = QueryBuilder(table=DailyReportDB.table).query().where(condition=f'create_time > "{date.today()}"').to_sql()
        print(sql)
        result = self.db.execute_sync(sql=sql[0],params=sql[1])
        return [ReportModel(**res)  for res in result]







if __name__ == '__main__':
    db = DailyReportDB()
    print(db.search_all())




