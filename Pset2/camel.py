camel=input("camelCase: ")
index=[]

for i in range(len(camel)):
    if camel[i].isupper():
        index.append(i)
count=0
if len(index)>0:
    for j in index:
        camel=camel[0:j+count]+"_"+camel[j+count].lower()+camel[j+count+1:]
        count+=1
else:
    snake=camel

print(f'snake_case: {camel}')