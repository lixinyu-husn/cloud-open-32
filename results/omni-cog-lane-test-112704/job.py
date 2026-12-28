import os,json,datetime
out=os.environ["CLOUD_RESULT_DIR"]
json.dump({"status":"cognition_lane_ok","at":datetime.datetime.utcnow().isoformat(),"ops":32},open(os.path.join(out,"COGNITION_SHARD.json"),"w"))
