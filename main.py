import pandas as pd

df=pd.DataFrame([[1,2,3],[4,5,6],[7,8,9]],columns=["A","B","C"])

print(df["A"])
print(df.info)

name={
    "Name":['Aniket','Shan'  ],
    "roll":["15",'18',],
    "age":["44",'88']
}
frame=pd.DataFrame(name)
print(frame)