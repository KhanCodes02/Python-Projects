class History:

  def __init__(self):
    self.calculation_history = []


  def add_history(self,operation,expression,result):

    #Store calculation in dictionary
    record = {
      "operation": operation,
      "expression": expression,
      "result": result
    }

    #Add record to history
    self.calculation_history.append(record)


  def show_history(self):

    #Check if history is empty
    if len(self.calculation_history)==0:
      print("No calculation history available")
      return

    print("\n========== CALCULATION HISTORY ==========")

    #Display calculation history
    for i,record in enumerate(self.calculation_history,start=1):
      print(f"{i}. {record['operation']}: {record['expression']} = {record['result']}")

    print("==========================================")


  def clear_history(self):

    #Clear calculation history
    self.calculation_history.clear()

    print("Calculation history cleared successfully!")
