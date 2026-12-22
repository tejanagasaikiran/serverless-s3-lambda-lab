import json
def lambda_handler(event, context=None):
 records=event.get("Records",[]); processed=[]
 for r in records:
  bucket=r["s3"]["bucket"]["name"]; key=r["s3"]["object"]["key"]
  if key.endswith(".csv"): processed.append({"bucket":bucket,"key":key,"status":"queued"})
 return {"statusCode":200,"body":json.dumps({"processed":processed})}
