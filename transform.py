import json
def transform(path_in, path_out):
    with open(path_in) as f:
        data=json.load(f)
    out=[{"id":int(d["id"]),"value":int(d["value"]),"value_x2":int(d["value"])*2} for d in data]
    with open(path_out,"w") as f:
        f.write(json.dumps(out))
if __name__=="__main__":
    transform("data/output.json","data/output_x2.json")
