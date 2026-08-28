def tokens_custo(texto:str, custo_por_tokens: float=0.0015)->dict:
    """Estimiativa aproximada baseada na media de 3.2 caracteres por token em portugues"""
    total_caracteres =len(texto)
    tokens_estimados=max(int(total_caracteres / 3.2),1)
    custo_estimado =(tokens_estimados /1000) * custo_por_tokens

    return{
        "Caracteres":total_caracteres,
        "Tokens_Estimados":tokens_estimados,
        "Custo":f"{custo_estimado:6f}"
    }

especificacao ="loren loren loren"
print ("Resultado",tokens_custo(especificacao))