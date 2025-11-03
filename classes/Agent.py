class Agent:
    total_agent = 0
    def __init__(self ,code_name:str ,clearance_level:int):
        self.code_name = code_name
        self._clearance_level = clearance_level
        Agent.total_agent += 1
    def get(self):
        return self._clearance_level
    def set(self ,value):
        if 10 <= value >=1:
            self._clearance_level = value



    def report(self):
        return f"Agent:{self.code_name}. Clearance Level: {self.get()}"

    @staticmethod
    def get_total_agents():
        return Agent.total_agent


