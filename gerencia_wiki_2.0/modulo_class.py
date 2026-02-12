import modulo_funccion as mf

pula = ('\n' * 2)
espaco = (' ' * 10)
bonitinho = '  ' + ('_-' * 40)

prompt_nome = '  Digite o nome da wiki para começar a wiki: \n  '
prompt_chave = '  Digite o nome do tópico da wiki:' + '\n  '
prompt_valor = '  Digite a informação do tópico: \n  '


class Wiki():
    '''Gerencia o funcionamento da wiki'''
    
    def __init__(self, wikis):
        '''Inicia a classe'''
        self.wikis = wikis
    
    
    def cria_wiki(self):
        '''Cria uma wiki'''
        continua_instancia = True
        
        while continua_instancia:
            continua = True
            
            nome = input(pula + prompt_nome)
            nome = nome.title()
            temp_nome = nome
            
            verifica = mf.verifica_nome(nome, self.wikis)
            if verifica == True:
                print(pula, ' -- Wiki inserida já existe --')
                continua_instancia = mf.continua_erro()
                if continua_instancia == False:
                    continua = False
            else:
                continua_instancia = False
                
                nome = {}
                nome['nome'] = temp_nome
                
                while continua:
                    chave = input(pula + prompt_chave)
                    valor = input(pula + prompt_valor)
                    chave = chave.title()
                    valor = valor.lower()
                    
                    nome[chave] = valor
                    
                    if valor in nome[chave]:
                        print(pula, '\n  Wiki salva com sucesso')
                        
                        continua = mf.continua()
                        if continua == True:
                            print(pula + bonitinho)
                    
                    else:
                        print(pula, '\n  -- Erro --')
                        continua = mf.continua_erro()
                
                self.wikis.append(nome)
    
    
    def exibir_wiki(self, entrada):
        '''Exibe a wiki'''
        texto = pula + bonitinho + pula + '  ' + entrada + ':' + pula
        
        for wiki in self.wikis:
            sorted(wiki)
            if wiki['nome'] == entrada:
                for chave, valor in wiki.items():
                    if chave != 'nome':
                        texto += '   ' + chave + ': \n'
                        texto += '    ' + valor + pula
        
        texto += bonitinho + pula
        return texto
    
    
    def exibir_topico(self, entrada):
        '''Exibe os tópicos de uma wiki'''
        texto = pula + bonitinho + pula + '  ' + entrada + ':' + pula
        conta = 0
        
        for wiki in self.wikis:
            if wiki['nome'] == entrada:
                for chave in wiki.keys():
                    if chave != 'nome':
                        if conta == 0:
                            texto += '  ' + chave + espaco
                            conta += 1                                          
                            
                        elif conta == 3:
                            texto += chave + pula
                            conta = 0
                            
                        else:
                            texto += chave + espaco
                            conta += 1
        
        texto += pula + bonitinho + pula
        return texto
    
    
    def filtra_chave(self, entrada):
        '''Retorna o nome das wikis com a entrada'''
        texto = pula + bonitinho + pula + '  As wikis que possuem o tópico '
        texto += entrada + ' são:' + pula
        verifica = 0
        conta = 0
        
        for wiki in self.wikis:
            if entrada in wiki:
                if conta == 0:
                    texto += '  ' + wiki['nome'] + espaco
                    verifica += 1
                    conta += 1                                               
                    
                elif conta == 3:
                    texto += wiki['nome'] + pula
                    conta = 0
                    
                else:
                    texto += wiki['nome'] + espaco
                    conta += 1
        
        if verifica > 0:
            texto += pula + bonitinho + pula
            return texto
        else:
            return 'erro'


    def filtra_valor(self, entrada):
        '''Retorna os tópicos e wikis com a entrada'''
        texto = pula + bonitinho + pula + '  As wikis e tópicos que possuem '
        texto += entrada + ' são:' + pula
        verifica = 0
        conta = 0
        
        for wiki in self.wikis:
            for chave in wiki.keys():
                if wiki[chave] == entrada:
                    if conta == 0:
                        texto += '  ' + wiki['nome'] + ':  ' + chave + espaco
                        verifica += 1
                        conta += 1                                               
                        
                    elif conta == 3:
                        texto += '  ' + wiki['nome'] + ':  ' + chave + pula
                        conta = 0
                        
                    else:
                        texto += '  ' + wiki['nome'] + ':  ' + chave + espaco
                        conta += 1
            
            if verifica > 0:
                texto += pula + bonitinho + pula
                return texto
            else:
                return 'erro'
