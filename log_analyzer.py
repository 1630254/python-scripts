import json

sfile = "/home/student/PYTHON-FOR-DEVOPS/day-04/app.log"
djfile = "/home/student/PYTHON-FOR-DEVOPS/day-04/log_summary.json"
dfile = "/home/student/PYTHON-FOR-DEVOPS/day-04/log_summary.txt"

try:
    sfo = open(sfile,"r")
    logs = sfo.readlines()

    sfo.close()
except FileNotFoundError:
    print(f"Log file not found: {sfile}")
    logs = []   # fallback to empty list
except Exception as e:
    print(f"Error reading log file: {e}")
    logs = []



info = 0
err = 0
warn = 0

for each_l in logs:
    #print (each_l)
    if "WARNING" in each_l:
        warn += 1
    elif "ERROR" in each_l:
        err += 1
    else:
        info += 1

log_summary= {}
log_summary["Error"] = err
log_summary["Warning"] = warn
log_summary["Info"] = info


try:
    dfoj = open(djfile,"w")
    json.dump(log_summary,dfoj,indent=4)
    dfoj.close()
except Exception as e:
    print (f"Error writing JSON file: {e}")

try:
    dfo = open(dfile,"w")
    for k,v in log_summary.items():
        dfo.write(f"{k}: {v}\n")
        print(f"{k}: {v}")

    dfo.close()
except Exception as e:
    print (f"Error writing text file: {e}")
