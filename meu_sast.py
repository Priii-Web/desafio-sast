import sys

def rodar_sast(arquivo_alvo):
    print("=" * 50)
    print("🛡️ EXECUÇÃO DO MEU PRIMEIRO SAST PYTHON (V1)")
    print("=" * 50)

    falhas = 0

    try:
        with open(arquivo_alvo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()

        for index, linha in enumerate(linhas, start=1):
            linha_limpa = linha.strip()

            # Se a linha estiver vazia ou começar com #, ignora (Evita Falso Positivo)
            if not linha_limpa or linha_limpa.startswith("#"):
                continue

            # Procura pela assinatura de risco 'verify=False'
            if "verify=False" in linha_limpa:
                print(f"\n🚨 [CRÍTICO] Linha {index}: Uso de 'verify=False' encontrado!")
                print(f"   👉 Código perigoso: `{linha_limpa}`")
                print("   💡 Mitigação: Remova o parâmetro ou mude para verify=True para ativar o SSL.")
                falhas += 1

        print("\n" + "=" * 50)
        print("🏁 RELATÓRIO FINAL")
        if falhas > 0:
            print(f"❌ RESULTADO: Código VULNERÁVEL ({falhas} falhas).")
            sys.exit(1)
        else:
            print("✅ RESULTADO: Nenhum problema crítico encontrado!")
        print("=" * 50)

    except FileNotFoundError:
        print(f"❌ Erro: O arquivo '{arquivo_alvo}' não foi encontrado.")

if __name__ == "__main__":
    # Verifica se o usuário passou o arquivo no terminal
    if len(sys.argv) < 2:
        print("❌ Erro: Você precisa passar o arquivo alvo!")
        print("👉 Exemplo de uso: python3 meu_sast.py codigo_vulneravel.py")
        sys.exit(1)

    # Pega o arquivo que você digitou no comando
    arquivo_para_escanear = sys.argv[1]
    rodar_sast(arquivo_para_escanear)

