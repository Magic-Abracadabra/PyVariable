from ast import literal_eval

def load(variable):
	with open(variable+'.pv', encoding='utf-8') as variable:
		return literal_eval(variable.read())

def save(variable, name):
	with open(name+'.pv', 'w', encoding='utf-8') as io:
		return io.write(str(variable))

del literal_eval
