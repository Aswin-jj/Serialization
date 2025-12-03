import pickle
import json

data = {"name": "Aswin", "age": 27}
with open('data.pkl', 'wb') as f:
    pickle.dump(data, f)


with open ("data.json",'w') as f:
    json.dump(data,f)  

with open("data.pkl",'rb') as f:
     loaded=pickle.load(f)
     print(loaded)

with open('data.json','r') as f:
    content = json.load(f) 
    print(content)    
