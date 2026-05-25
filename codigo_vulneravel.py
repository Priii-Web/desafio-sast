import requests

def conectar_servidor():
    print("Tentando conectar à API interna da empresa...")
    
    # 🚨 FALHA DE SEGURANÇA (OWASP A02:2021)
    # verify=False desliga a validação do certificado SSL!
    # Isso deixa a rede aberta para ataques de interceptação (MitM).
    resposta = requests.get("https://empresa.internal", verify=False)
    return resposta.json()
