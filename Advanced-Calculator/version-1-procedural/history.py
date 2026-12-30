#==========================#
#    CALCULATION HISTORY   #
#==========================#

#Stores calculation history
calculation_history=[]


#==========================#
#       ADD HISTORY        #
#==========================#

def add_history(operation,expression,result):

  #Store calculation details
  record={
    "operation":operation,
    "expression":expression,
    "result":result
  }

  calculation_history.append(record)


#==========================#
#       SHOW HISTORY       #
#==========================#

def show_history():

  #Check whether history is empty
  if len(calculation_history)==0:
    print("No calculation history available")
    return

  print("\n========== CALCULATION HISTORY ==========")

  #Display all previous calculations
  for i,record in enumerate(calculation_history,start=1):

    print(f"{i}. {record['operation']}: {record['expression']} = {record['result']}")

  print("==========================================")


#==========================#
#      CLEAR HISTORY       #
#==========================#

def clear_history():

  #Clear all stored calculations
  calculation_history.clear()

  print("Calculation history cleared successfully!")