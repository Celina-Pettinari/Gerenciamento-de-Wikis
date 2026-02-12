pula = ('\n' * 2)

def retorna_prompt(pedido):
    '''Reduz linhas do codigo pertencente'''
    
    if pedido == 'menu':
        prompt = pula + '  Escolha o que deseja fazer: \n   * A- '
        prompt += 'Exibir uma wiki \n   * B- Exibir topicos de uma wiki'
        prompt += '\n   * C- Alterar dados \n   * D- Filtrar \n   '
        prompt += '* E- Excluir \n   * F- Criar \n\n  '
        prompt +='(Digite "sair" para fechar programa) \n  '
        return prompt
    
    elif pedido == 'a':
        prompt = pula + '  Digite exatamente a wiki desejada: \n  '
        return prompt
    
    elif pedido == 'b':
        prompt = pula + '  Digite exatamente a wiki que deseja '
        prompt += 'ver os tópicos: \n  '
        return prompt
    
    elif pedido == 'c':
        prompt = pula
        prompt += '  Digite exatamente a wiki que deseja alterar: \n  '
        return prompt
    
    elif pedido == 'c_chave':
        prompt = pula
        prompt += '  Digite exatamente o tópico que deseja alterar: \n  '
        return prompt
    
    elif pedido == 'c_valor':
        prompt = pula
        prompt += '  Digite a nova informação: \n  '
        return prompt
    
    elif pedido == 'd':
        prompt = pula + '  Deseja filtrar: \n   * A- Tópico \n   * B- Dados'
        prompt += '\n  '
        return prompt
    
    elif pedido == 'd_chave':
        prompt = pula
        prompt += '  Digite exatamente o tópico que deseja filtrar: \n  '
        return prompt
    
    elif pedido == 'd_valor':
        prompt = pula
        prompt += '  Digite exatamente o dado que deseja filtrar: \n  '
        return prompt
    
    elif pedido == 'e':
        prompt = pula + '  Digite exatamente a wiki que deseja excluir: \n  '
        return prompt
    
    elif pedido == 'e_menu':
        prompt = pula + '  Deseja excluir: \n   * A- Wiki \n   * B- Tópico'
        prompt += '\n  '
        return prompt
    
    elif pedido == 'e_chave':
        prompt = pula + '  Digite exatamente o tópico que deseja excluir:'
        prompt += '\n  '
        return prompt
        
    elif pedido == 'f':
        prompt = pula + '  Deseja criar: \n   * A- Wiki \n   * B- Tópico'
        prompt += '\n  '
        return prompt
    
    elif pedido == 'f_chave':
        prompt = pula + '  Digite exatamente o tópico que deseja criar: \n  '
        return prompt
    
    elif pedido == 'f_valor':
        prompt = pula
        prompt += '  Digite a informação do tópico: \n  '
        return prompt
    
    else:
        return '-----------Error-----------'
