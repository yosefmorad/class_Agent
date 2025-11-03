from classes.Agent import Agent
class CyberAgent(Agent):
    def __init__(self  ,code_name ,clearance_level ,specialization):
        super().__init__(code_name ,clearance_level)
        self.specialization = specialization

    def report(self):
        return f"specialization:{self.specialization} {super().report()}"

