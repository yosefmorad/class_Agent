class AgencyDirector:
    _instance = None
    @staticmethod
    def get_instance():
        if AgencyDirector._instance == None:
            AgencyDirector._instance =AgencyDirector()
        return AgencyDirector._instance

