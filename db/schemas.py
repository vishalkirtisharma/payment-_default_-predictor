from pydantic import BaseModel,ConfigDict



class UserBase(BaseModel):
    username:str
    email:str
    password:str


class UserDisplay(BaseModel):
    username:str
    email:str
    is_active:bool
    
    # class Config:
    #     from_attributes = True
    model_config = ConfigDict(from_attributes=True)

class CreditData(BaseModel):
    LIMIT_BAL: int
    AGE: int
    PAY_0: int
    PAY_2: int
    PAY_3: int
    PAY_4: int
    PAY_5: int
    PAY_6: int
    BILL_AMT1: int
    BILL_AMT2: int
    BILL_AMT3: int
    BILL_AMT4: int
    BILL_AMT5: int
    BILL_AMT6: int
    PAY_AMT1: int
    PAY_AMT2: int
    PAY_AMT3: int
    PAY_AMT4: int
    PAY_AMT5: int
    PAY_AMT6: int
    SEX_2: int
    EDU_1: int
    EDU_2: int
    EDU_3: int
    EDU_4: int
    EDU_5: int
    EDU_6: int
    MAR_1: int
    MAR_2: int
    MAR_3: int
    
    # class Config:
    #     json_schema_extra = {
    #         "example": {
    #             "LIMIT_BAL": 200000,
    #             "AGE": 30,
    #             "PAY_0": 0,
    #             "PAY_2": 0,
    #             "PAY_3": 0,
    #             "PAY_4": 0,
    #             "PAY_5": 0,
    #             "PAY_6": 0,
    #             "BILL_AMT1": 50000,
    #             "BILL_AMT2": 48000,
    #             "BILL_AMT3": 47000,
    #             "BILL_AMT4": 46000,
    #             "BILL_AMT5": 45000,
    #             "BILL_AMT6": 44000,
    #             "PAY_AMT1": 10000,
    #             "PAY_AMT2": 9000,
    #             "PAY_AMT3": 8000,
    #             "PAY_AMT4": 7000,
    #             "PAY_AMT5": 6000,
    #             "PAY_AMT6": 5000,
    #             "SEX_2": 1,
    #             "EDU_1": 0,
    #             "EDU_2": 1,
    #             "EDU_3": 0,
    #             "EDU_4": 0,
    #             "EDU_5": 0,
    #             "EDU_6": 0,
    #             "MAR_1": 1,
    #             "MAR_2": 0,
    #             "MAR_3": 0
    #         }
    #     }
        
    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "LIMIT_BAL": 200000,
                "AGE": 30,
                "PAY_0": 0,
                "PAY_2": 0,
                "PAY_3": 0,
                "PAY_4": 0,
                "PAY_5": 0,
                "PAY_6": 0,
                "BILL_AMT1": 50000,
                "BILL_AMT2": 48000,
                "BILL_AMT3": 47000,
                "BILL_AMT4": 46000,
                "BILL_AMT5": 45000,
                "BILL_AMT6": 44000,
                "PAY_AMT1": 10000,
                "PAY_AMT2": 9000,
                "PAY_AMT3": 8000,
                "PAY_AMT4": 7000,
                "PAY_AMT5": 6000,
                "PAY_AMT6": 5000,
                "SEX_2": 1,
                "EDU_1": 0,
                "EDU_2": 1,
                "EDU_3": 0,
                "EDU_4": 0,
                "EDU_5": 0,
                "EDU_6": 0,
                "MAR_1": 1,
                "MAR_2": 0,
                "MAR_3": 0
            }
        }
    )
    
class TokenBase(BaseModel):
    access_token:str
    token_type:str