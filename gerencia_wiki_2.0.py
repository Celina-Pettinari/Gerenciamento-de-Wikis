## 18/01/2026 - 19/01/2026
## Capitulo 8 e 9
## Livro 'Curso Intesivo de Python'

import modulo_class
import modulo_funccion as mf
import modulo_prompt as mp

continua_geral = True
wikis = []
pula = ('\n' * 2)
bonitinho ='  ' + ('_-' * 40) + pula

while continua_geral:
    my_modulo = modulo_class.Wiki(wikis)
    continua_etapa = True
    
    if wikis:
        texto = mf.nome_wikis(wikis)
        texto = pula + bonitinho + texto
        
        print(texto)
        prompt = mp.retorna_prompt('menu')
        entrada = input(prompt)
        entrada = entrada.lower()
        
        
        ## Entrada A 'Exibir uma wiki'
        
        if entrada == 'a':
            while continua_etapa:
                prompt = mp.retorna_prompt('a')
                entrada = input(prompt)
                entrada = entrada.title()
                
                verifica = mf.verifica_nome(entrada, wikis)
                if verifica:
                    print(my_modulo.exibir_wiki(entrada))
                    continua_etapa = mf.continua()
                
                else:
                    print(pula, ' -- Wiki não encontrada --')
                    continua_etapa = mf.continua_erro()
        
        
        ## Entrada B 'Exibir topicos de uma wiki'
        
        elif entrada == 'b':
            while continua_etapa:
                prompt = mp.retorna_prompt('b')
                entrada = input(prompt)
                entrada = entrada.title()
                
                verifica = mf.verifica_nome(entrada, wikis)
                if verifica:
                    print(my_modulo.exibir_topico(entrada))
                    continua_etapa = mf.continua()
                
                else:
                    print(pula, ' -- Wiki não encontrada --')
                    continua_etapa = mf.continua_erro()
    
        
        ## Entrada C 'Alterar dados'
        
        elif entrada == 'c':
            while continua_etapa:
                prompt = mp.retorna_prompt('c')
                entrada = input(prompt)
                entrada = entrada.title()
                
                verifica = mf.verifica_nome(entrada, wikis)
                
                if verifica:
                    for wiki in wikis:
                        if wiki['nome'] == entrada:
                            prompt = mp.retorna_prompt('c_chave')                        
                            
                            chave = input(prompt)
                            chave = chave.title()
                            
                            if chave in wiki:
                                prompt = mp.retorna_prompt('c_valor')
                                valor = input(prompt)
                                
                                wiki[chave] = valor
                                
                                if wiki[chave] == valor:
                                    print('\n') 
                                    print('  Tópico alterado com sucesso')
                                    continua_etapa = mf.continua()
                                
                                else:
                                    print(pula, ' -- erro --')
                                    continua_etapa = mf.continua_erro()
                                    
                            else:
                                print(pula, ' -- Wiki não encontrada --')
                                continua_etapa = mf.continua_erro()                
                else:
                    print(pula, ' -- Wiki não encontrada --')
                    continua_etapa = mf.continua_erro()
        
        
        ## Entrada D 'Filtrar'
        
        if entrada == 'd':
            while continua_etapa:
                prompt = mp.retorna_prompt('d')
                entrada = input(prompt)
                
                if entrada == 'a':
                    prompt = mp.retorna_prompt('d_chave')
                    entrada = input(prompt)
                    entrada = entrada.title()
                    
                    texto = my_modulo.filtra_chave(entrada)
                    
                    if texto == 'erro':
                        print(pula, ' -- Tópico não encontrado --')
                        continua_etapa = mf.continua_erro()
                    else:
                        print(texto)
                        continua_etapa = mf.continua()
                
                elif entrada == 'b':
                    prompt = mp.retorna_prompt('d_valor')
                    entrada = input(prompt)
                    entrada = entrada.lower()
                    
                    texto = my_modulo.filtra_valor(entrada)
                    
                    if texto == 'erro':
                        print(pula, ' -- Valor não encontrado --')
                        continua_etapa = mf.continua_erro()
                    else:
                        print(texto)
                        continua_etapa = mf.continua()
                    
                elif entrada == 'sair':
                    continua_etapa = False
        
        
        ## Entrada E 'Excluir'
        
        if entrada == 'e':
            while continua_etapa:
                prompt = mp.retorna_prompt('e')
                nome = input(prompt)
                nome = nome.title()
                
                verifica = mf.verifica_nome(nome, wikis)
                
                if verifica:
                    prompt = mp.retorna_prompt('e_menu')
                    entrada = input(prompt)
                    entrada = entrada.lower()
                    
                    if entrada == 'a':
                        for wiki in wikis:
                            if wiki['nome'] == nome:
                                wikis.remove(wiki)
                                del wiki
                                
                                print(pula, ' Wiki excluida com sucesso \n')
                                continua_etapa = mf.continua()
                    
                    elif entrada == 'b':
                        conta = 0
                        
                        prompt = mp.retorna_prompt('e_chave')
                        entrada = input(prompt)
                        entrada = entrada.title()
                        
                        if entrada == 'sair':
                            continua_etapa = False
                            continue
                        
                        for wiki in wikis:
                            if wiki['nome'] == nome:
                                if entrada in wiki.keys():
                                    del wiki[entrada]
                                    conta += 1
                        
                        if conta > 0:
                            print(pula, ' Tópico excluido com sucesso \n')
                            continua_etapa = mf.continua()
                        else:
                            print(pula, ' -- Tópico não encontrado --')
                            continua_etapa = mf.continua_erro()
                    
                    elif entrada == 'sair':
                        continua_etapa = False
                else:
                    print(pula, ' -- Wiki não encontrada --')
                    continua_etapa = mf.continua_erro()
        
        
        ## Entrada F 'Criar'
        
        if entrada == 'f':
            while continua_etapa:
                prompt = mp.retorna_prompt('f')
                entrada = input(prompt)
                entrada = entrada.lower()
                
                if entrada == 'a':
                    my_modulo.cria_wiki()
                
                elif entrada == 'b':
                    prompt = mp.retorna_prompt('a')
                    nome = input(prompt)
                    nome = nome.title()
                    
                    verifica = mf.verifica_nome(nome, wikis)
                    
                    if verifica:
                        conta = 0
                        
                        prompt = mp.retorna_prompt('f_chave')
                        chave = input(prompt)
                        chave = nome.title()
                        
                        for wiki in wikis:
                            if chave in wiki.keys:
                                conta += 1
                        
                        if conta > 0:
                            print(pula, ' -- Tópico inserido já existe --')
                            continua_etapa = mf.continua_erro()
                            
                        else:
                            prompt = mp.retorna_prompt('f_valor')
                            valor = input(prompt)
                            valor = valor.lower()
                            
                            nome[chave] = valor
                            
                            if valor in nome[chave]:
                                print(pula, ' Tópico criado com sucesso \n')
                                continua_etapa = mf.continua()
                            else:
                                print(pula, '\n  -- Erro --')                
                                continua = mf.continua_erro()
                elif entrada == 'sair':
                        exit()
    
    
    ## Cria a primeira wiki
    
    else:
        print(bonitinho, ' -- Nenhuma wiki encontrada --')
        my_modulo.cria_wiki()
