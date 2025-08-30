import csv, json, os
def ingest_csv(path_in, path_out):
    rows=[]
    with open(path_in, newline="") as f:
        r=csv.DictReader(f)
        for row in r:
            rows.append(row)
    with open(path_out,"w") as f:
        f.write(json.dumps(rows))
if __name__=="__main__":
    os.makedirs("data", exist_ok=True)
    if not os.path.exists("data/input.csv"):
        with open("data/input.csv","w") as f:
            f.write("id,value\n1,10\n2,20\n")
    ingest_csv("data/input.csv","data/output.json")
