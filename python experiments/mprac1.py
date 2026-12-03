data=[
    ['sunny','warm','strong','warm','noraml','same','yes'],
    ['Rainy','cold','strong','cold','High','change','No'],
    ['sunny','warm','strong','warm','noraml','same','yes'],
    ['sunny','warm','strong','warm','High','change','yes']
    ]
h=['0']*6
for row in data:
    if row[-1]=='yes':
        for i in range(6):
            if h[i]=='0':
                h[i]=row[i]
            elif h[i]!=row[i]:
                h[i]='?'

print("hypothesis",h)

    
