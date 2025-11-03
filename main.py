from classes.Agent import Agent

from classes.cyberagent import CyberAgent
# p =  FieldAgent("y" ,2 ,"eran")
# m = CyberAgent("D" ,1 ,"hakink")
# x= [p ,m]
#
def polymorphism(subclass:list[Agent]):
     for agent in subclass:
         print(agent.report())

yosef = CyberAgent("y" ,3 ,4)
print(yosef.get_total_agents())
yose = CyberAgent("y",3 ,4)
yos = CyberAgent("y",3 ,4)
yo = CyberAgent("y",3 ,4)
yoses = CyberAgent("y",3 ,4)
print(yose.get_total_agents())
print(Agent.get_total_agents())