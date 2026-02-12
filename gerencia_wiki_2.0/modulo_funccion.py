espaco = (' ' * 10)

def resposta(entrada):
    '''Retorna entrada simplificada'''
    
    if entrada.lower() == 's':
        return 's'
        
    elif entrada.lower() == 'sim':
        return 's'
        
    elif entrada.lower() == 'n':
        return 'n'
        
    elif entrada.lower() == 'nao':
        return 'n'
    
    elif entrada.lower() == 'não':
        return 'n'
    
    else:
        return 'i'

def continua_erro():
    '''Cria um retorno para o loop while de erro'''
    continua = True
    
    while continua:
        entrada = input('  Deseja tentar novamente? \n  ')
        entrada = resposta(entrada)
        
        if entrada == 's':
            continua = False
            return True
        
        elif entrada == 'n':
            continua = False
            return False

def continua():
    '''Cria um retorno para o loop while atual'''
    continua = True
    
    while continua:
        entrada = input('  Deseja repetir a ação? \n  ')
        entrada = resposta(entrada)
        
        if entrada == 's':
            continua = False
            return True
        
        elif entrada == 'n':
            continua = False
            return False
            

########################################################

def nome_wikis(lista):
    '''Cria um texto que lista os nomes das wikis'''
    texto = ''
    conta = 0
    
    for item in lista:
        if conta == 0:
            texto += '  ' + item['nome'] + espaco
            conta += 1
            
        elif conta == 3:
            texto += item['nome'] + '\n\n  '
            conta = 0
            
        else:
            texto += item['nome'] + espaco
            conta += 1
    
    return texto

def verifica_nome(entrada, lista):
    '''Pega o nome da wiki na entrada e verifica se existe'''
    conta = 0
    
    for item in lista:
        if entrada in item['nome']:
            conta += 1
    
    if conta > 0:
        return True
    else:
        return False
