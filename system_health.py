import psutil #import library from outside

def check_cpu_threshold ():
    try:
        user_cpu = int(input("Enter the CPU threshold (10-100): "))
        if user_cpu < 10 or user_cpu > 100:
            raise ValueError ("Threshold must be between 10-100.")
    except ValueError as e:
        print (f"Enter a numerical value: {e}")
        return
    try:
        current_cpu = psutil.cpu_percent (interval=1)
        print (f"Current CPU utilization is: {current_cpu}")


        if current_cpu > user_cpu:
            print ("CPU alert email send..") # dummy email

        else:
            print ("CPU is in safe state..")
    except Exception as e:
        print (f"Error fetching CPU utilization: {e}")


def check_disk_utilization():
    try:
        disk_utilization = {}
        mp_l = []
        for each_d in psutil.disk_partitions():
            mp_l.append(each_d[1])

        for each_mp in mp_l:
            mp_u = psutil.disk_usage(each_mp)
            disk_utilization[each_mp]=mp_u.percent

        print (disk_utilization)
        #return (disk_utilization)
    except PermissionError:
            print(f"Skipping {each_mp} (Permission denied)")
    except FileNotFoundError:
            print(f"Skipping {each_mp} (Not found)")
    except Exception as e:
            print(f"Error checking {each_mp}: {e}")




def check_memory_utilization():
    #print (psutil.virtual_memory())
    try:
        mu = psutil.virtual_memory()
        print(f"Total avilable memory: {mu.total/(1000*1000):.2f} MB")
        print(f"Total used memory: {mu.used/(1000*1000):.2f} MB")
        print(f"Total free memory: {mu.free/(1000*1000):.2f} MB")
        print(f"Total used percentage: {mu.percent}%")
    
    except Exception as e:
        print (f"Error fetching memory utilization: {e}")

def main():
    print ("========== CPU Utilization ==========")
    try:
        check_cpu_threshold()
    except Exception as e:
        print ("CPU check failed..!! {e}")

    print ("========== Disk Utilization ==========")
    try:
        check_disk_utilization()
    except Exception as e:
        print ("CPU check failed..!! {e}")

    print ("========== Memory Utilization ==========")
    
    try:
        check_memory_utilization()
    except Exception as e:
        print ("CPU check failed..!! {e}")
    
    return None

if __name__ == "__main__":
    main()