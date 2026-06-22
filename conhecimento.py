def criar_base(nome_arquivo):
    conteudo = """PERGUNTA: oi
RESPOSTA: Oi! Tudo bem? Posso te ajudar a ter mais privacidade na sua vida digital.

---
PERGUNTA: tudo bem
RESPOSTA: que servico vc usa no dia dia.

---
PERGUNTA: google
RESPOSTA: google e muito pouco privado tem outras opicoes.

---
PERGUNTA: qual eu uso
RESPOSTA: tem proton tem tuta e outros.

---
PERGUNTA: e no android
RESPOSTA: f droid e uma loja de aplicativos com foco em privacidade.

---
PERGUNTA: e no computador
RESPOSTA:  eu recomendo o uso do linux eu recomedo pop os e zorin os . qual vc quer mais?

---
PERGUNTA: eu quero usar proton 
RESPOSTA: o proton tem proton mail proton vpn proton pass proton drive e proton calendar.

---
PERGUNTA: quero usar tuta
RESPOSTA:  o tuta tem tuta mail e tuta calendar.

---
PERGUNTA: quero usar o f droid no android como eu faco
RESPOSTA: la tem alta vareedade de apps privados mais alguns que nao verfique antes de intalar varfique o codigo fonte e os plobemas pra evitar virus.

---
PERGUNTA: o que a google faz de mal comigo
RESPOSTA: eles coletao cada clique cada botao tudo e enviado e comparilhado com seus parceiros digitais e eles pode tem falhas de seguranca.

---
PERGUNTA: obrigado
RESPOSTA: de nada.
"""
    with open(nome_arquivo, "w", encoding="utf8") as arquivo:
        arquivo.write(conteudo)
