import json

class LogAnalyzer(object):
    

    def __init__(self,srcfile,dstfile,dstjsfile):
        self.sfile = srcfile
        self.djfile = dstjsfile
        self.dfile = dstfile

    def read_file (self):
        try:
            sfo = open(self.sfile,"r")
            self.logs = sfo.readlines()
            sfo.close()
        except FileNotFoundError:
            print(f"Log file not found: {self.sfile}")
            self.logs = []   # fallback to empty list
        except Exception as e:
            print(f"Error reading log file: {e}")
            self.logs = []
        return (self.logs)

        
    def log_parsing(self):
        if not self.logs:
            print("No logs to parse.")
            return {}

        info = 0
        err = 0
        warn = 0
        for each_l in self.logs:
            #print (each_l)
            if "WARNING" in each_l:
                warn += 1
            elif "ERROR" in each_l:
                err += 1
            else:
                info += 1
        
        self.log_summary= {}
        self.log_summary["Error"] = err
        self.log_summary["Warning"] = warn
        self.log_summary["Info"] = info
        #print (log_summary)
        return (self.log_summary)
    
    def create_log_summary (self):
        for k,v in self.log_summary.items():
            print(f"{k}: {v}")
            
        return None 
    
    def create_log_summary_text (self):
        try:
            dfo = open(self.dfile,"w")
            for k,v in self.log_summary.items():
                dfo.write(f"{k}: {v}\n")
            dfo.close()
        except Exception as e:
            print (f"Error writing text file: {e}")
        return None
    
    def create_log_summary_json (self):
        try:
            dfoj = open(self.djfile,"w")
            json.dump(self.log_summary,dfoj,indent=4)
            dfoj.close()
        except Exception as e:
            print (f"Error writing JSON file: {e}")


def main():
    logObj = LogAnalyzer(
        "/home/student/PYTHON-FOR-DEVOPS/day-05/app.log",
        "/home/student/PYTHON-FOR-DEVOPS/day-05/log_summary.txt",
        "/home/student/PYTHON-FOR-DEVOPS/day-05/log_summary.json")
    logObj.read_file()
    logObj.log_parsing()
    logObj.create_log_summary()
    logObj.create_log_summary_text()
    logObj.create_log_summary_json ()
    return None



if __name__ == "__main__":
    main ()