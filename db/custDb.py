import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

from Client.mysqlClient import MySQLClient


class CustomerBO(BaseModel):
    """
    客户信息业务对象 (BO)
    对应数据库表: ai_db.customer
    """

    id: int = Field(..., description="主键，自增ID")

    customer_name: str = Field(
        ...,
        max_length=100,
        description="客户姓名"
    )

    customer_age: Optional[int] = Field(
        None,
        ge=0, lt=150,
        description="客户年龄"
    )

    customer_gender: Optional[str] = Field(
        None,
        max_length=10,
        description="客户性别，如：男、女"
    )

    customer_education: Optional[str] = Field(
        None,
        max_length=50,
        description="客户学历，如：本科、硕士"
    )

    customer_phone: Optional[str] = Field(
        None,
        max_length=20,
        description="客户手机号码（唯一）"
    )

    customer_email: Optional[str] = Field(
        None,
        max_length=100,
        description="客户邮箱"
    )

    created_time: Optional[datetime] = Field(
        None,
        description="录入时间"
    )

    updated_time: Optional[datetime] = Field(
        None,
        description="更新时间"
    )

    created_by: str = Field(
        ...,
        max_length=50,
        description="录入人（谁录入的这条数据）"
    )

    entry_channel: str = Field(
        ...,
        max_length=20,
        description="录入渠道：0-AI录入；1-手动录入；2-其他来源"
    )

    customer_status: str = Field(
        ...,
        max_length=20,
        description="客户状态：0-未联系；1-已联系无意向；2-已联系有意向；3-已来访；4-已来访未成交；5-已来访已成交"
    )

    original_info: Optional[str] = Field(
        None,
        description="客户原始信息（如AI解析的原始文本、导入的原始记录等）"
    )

    class ConfigDict:
        orm_mode = True  # 支持从 SQLAlchemy 模型直接转换
        from_attributes = True  # Pydantic v2 兼容
        json_encoders = {
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")  # 格式化时间输出
        }
        json_schema_extra = {
            "example": {
                "id": 1,
                "customer_name": "张三",
                "customer_age": 28,
                "customer_gender": "男",
                "customer_education": "本科",
                "customer_phone": "13800138000",
                "customer_email": "zhangsan@example.com",
                "created_time": "2025-04-05 10:00:00",
                "updated_time": "2025-04-05 10:00:00",
                "created_by": "admin",
                "entry_channel": "0",
                "customer_status": "2",
                "original_info": "客户通过官网表单提交咨询，表达了对课程的兴趣。"
            }
        }


class CustomerVO(BaseModel):
    """
    客户信息视图对象 (VO)
    用于对外展示，仅包含核心信息
    """

    customer_name: str = Field(
        ...,
        description="客户姓名",
        max_length=100
    )

    customer_age: Optional[int] = Field(
        None,
        description="客户年龄",
        ge=0,
        lt=150
    )

    customer_gender: Optional[str] = Field(
        None,
        description="客户性别",
        max_length=10
    )

    customer_education: Optional[str] = Field(
        None,
        description="客户学历",
        max_length=50
    )

    customer_phone: Optional[str] = Field(
        None,
        description="客户手机号码",
        max_length=20
    )

    customer_email: Optional[str] = Field(
        None,
        description="客户邮箱",
        max_length=100
    )

    created_by: str = Field(
        ...,
        description="录入人",
        max_length=50
    )

    entry_channel: str = Field(
        ...,
        description="录入渠道：0-AI录入；1-手动录入；2-其他来源",
        max_length=20
    )

    class ConfigDict:
        # 支持从 ORM 模型（如 SQLAlchemy）直接转换
        orm_mode = True
        from_attributes = True  # Pydantic v2 兼容

        # 示例数据，用于 API 文档（如 Swagger）
        json_schema_extra = {
            "example": {
                "customer_name": "张三",
                "customer_age": 28,
                "customer_gender": "男",
                "customer_education": "本科",
                "customer_phone": "13800138000",
                "customer_email": "zhangsan@example.com",
                "created_by": "admin",
                "entry_channel": "0"
            }
        }



class CustomerDb:

    def __init__(self, db = None):
        if not db:
            self.db = MySQLClient()


    def insert_by_body(self,body: CustomerVO):
        sql = """
              INSERT INTO customer (customer_name, customer_age, customer_gender, \
                                    customer_education, customer_phone, customer_email, \
                                    created_by, entry_channel) \
              VALUES (%(customer_name)s, %(customer_age)s, %(customer_gender)s, \
                      %(customer_education)s, %(customer_phone)s, %(customer_email)s, \
                      %(created_by)s, %(entry_channel)s) \
              """
        self.db.execute_sync(sql=sql,params=body.model_dump())


if __name__ == "__main__":
    db = CustomerDb()
    db.insert_by_body(CustomerVO(
    customer_name="张三",
    customer_age=28,
    customer_gender="男",
    customer_education="本科",
    customer_phone=uuid.uuid4().hex[:20],
    customer_email="zhangsan@example.com",
    created_by="admin",
    entry_channel="0"
))
