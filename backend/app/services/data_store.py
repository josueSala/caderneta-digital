from uuid import uuid4
class DataStore:
    def __init__(self):
        self.classes={}; self.students={}; self.incidents={}; self.measures={}
        self.seed()
    def id(self): return str(uuid4())
    def seed(self):
        c1={"id":self.id(),"name":"10.ª A","grade":"10.ª Classe","shift":"Manhã"}
        c2={"id":self.id(),"name":"9.ª B","grade":"9.ª Classe","shift":"Tarde"}
        self.classes[c1["id"]]=c1; self.classes[c2["id"]]=c2
        for code,name,c,grade in [("EST-001","Ana Paula Manuel",c1,"10.ª Classe"),("EST-002","Bruno Mateus",c1,"10.ª Classe"),("EST-003","Carla Domingos",c2,"9.ª Classe")]:
            sid=self.id(); self.students[sid]={"id":sid,"code":code,"name":name,"class_id":c["id"],"class_name":c["name"],"grade":grade,"status":"Activo"}
store=DataStore()
