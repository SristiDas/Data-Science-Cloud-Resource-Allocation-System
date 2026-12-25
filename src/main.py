requests = int(input("Enter number of incoming requests: "))
processing_time = float(input("Enter average processing time per request: "))
cpu = int(input("Enter available CPU cores: "))
ram = float(input("Enter available RAM in GB: "))
priority = int(input("Enter workload priority (1-Low, 2-Medium, 3-High): "))

# Input validation
if requests < 0 or processing_time <= 0 or cpu < 0 or ram < 0:
    print("Invalid input")

elif priority < 1 or priority > 3:
    print("Invalid workload priority")

else:

    # Classify workload
    if requests < 100:
        workload = "Low"

    elif requests <= 500:
        workload = "Medium"

    elif requests <= 1000:
        workload = "High"

    else:
        workload = "Critical"

    print("Workload classification:", workload)

    # Resource allocation
    if workload == "High" or workload == "Critical":

        if cpu >= 8:
            print("CPU resources: Sufficient")

            if ram >= 16:
                print("RAM resources: Sufficient")

                # Check workload priority
                if priority == 1:
                    print("Priority: Low")
                    print("Resource allocation: Normal")

                elif priority == 2:
                    print("Priority: Medium")
                    print("Resource allocation: Enhanced monitoring")

                else:
                    print("Priority: High")

                    if workload == "Critical":
                        print("IMMEDIATE RESOURCE ALLOCATION REQUIRED")
                    else:
                        print("High-priority resource allocation")

            else:
                print("Insufficient RAM")
                print("Recommendation: Scale up RAM")

        else:
            print("Insufficient CPU cores")
            print("Recommendation: Scale up CPU resources")

    else:
        print("Current resources are sufficient for this workload")

print()
