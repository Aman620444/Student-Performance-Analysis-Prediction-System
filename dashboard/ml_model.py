def predict_result(math,science,english,attendance):
 avg=(math+science+english)/3
 return 'Pass' if avg>=40 and attendance>=75 else 'Fail'
