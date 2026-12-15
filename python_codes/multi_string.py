first = 'Hello'
second = 'World'
# message = first + ' ' + second + '.welcome'

# message = '{} ,{} .welcome' .format(first,second)

message = f'{first.upper()} ,{second.lower()}.  welcome' #This is *F string* it works only on version above 3.0.0
print(message)
