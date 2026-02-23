import argparse
import json

class LogAnalyzer(object):
    

    def __init__(self,srcfile):
        self.sfile = srcfile
        #self.djfile = dstjsfile
        #self.dfile = dstfile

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

        
    def log_parsing(self,level):
        self.level = level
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
        if self.level == "WARNING":
            self.log_summary["Warning"] = warn
            return (self.log_summary)
        elif self.level == "ERROR":
            self.log_summary["Error"] = err
            return (self.log_summary)
        elif self.level == "INFO":
            self.log_summary["Info"] = info
            return (self.log_summary)
        else:
            self.log_summary["Error"] = err
            self.log_summary["Warning"] = warn
            self.log_summary["Info"] = info
            return (self.log_summary)
    
    def create_log_summary (self):
        for k,v in self.log_summary.items():
            print(f"{k}: {v}")
            
        return None 
    
    def create_log_summary_text (self,log_summary_f):
        self.dfile = log_summary_f
        if self.dfile != None:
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

    parser = argparse.ArgumentParser()
    parser.add_argument ("-f", "--file", required=True, help="Providing Logfile source is compulsary..!!")
    parser.add_argument ("-o", "--out")
    parser.add_argument ("-l", "--level", choices=["WARNING","ERROR","INFO"])
    

    args = parser.parse_args()

    #print(args.file)
    srcfile = args.file
    #print(args.out)
    #print(args.level)
    log_level = args.level
    # File to READ
    logObj = LogAnalyzer(srcfile)
    logObj.read_file()

    # Defining Log Level
    logObj.log_parsing(log_level)

    logObj.create_log_summary()

    log_summary_f = args.out

    logObj.create_log_summary_text(log_summary_f)

    
    #logObj.create_log_summary_json ()
    return None



if __name__ == "__main__":
    main ()