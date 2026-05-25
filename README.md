# 🛡️ Motor SAST Customizado & Pipeline DevSecOps

Projeto prático desenvolvido para consolidar conhecimentos em **Desenvolvimento Backend**, **Cibersegurança (AppSec)** e **Políticas de Segurança da Informação (PSI)**.

Este repositório materializa o conceito de **Shift-Left Security**, integrando um scanner de análise estática de código (SAST) customizado direto em uma esteira de automação (CI/CD).

## 🚀 O Projeto

O projeto é dividido em três pilares fundamentais:
1. **`meu_sast.py`**: Um motor de varredura construído em Python 3. Ele atua como uma ferramenta CLI que recebe um arquivo alvo, limpa as linhas, ignora falsos positivos (comentários) e busca assinaturas de códigos vulneráveis.
2. **`codigo_vulneravel.py`**: Um script de teste backend que simula a desativação da validação SSL (`verify=False`), violando as diretrizes da **OWASP Top 10 (A02:2021 - Cryptographic Failures)**.
3. **Pipeline GitHub Actions**: Esteira automatizada que acorda a cada `git push`, executa o scanner na nuvem e valida se o código está seguro antes de permitir o deploy.

## 🛠️ Tecnologias Utilizadas

* **Linguagem Principal:** Python 3 (Manipulação de Arquivos e Lógica CLI)
* **Automação de Esteira:** GitHub Actions (YAML Workflows)
* **Governança e Conformidade:** Diretrizes OWASP Top 10 e Políticas de Desenvolvimento Seguro (PSI)

## 🕵️‍♂️ Engenharia Contra Falsos Positivos

Durante o desenvolvimento da ferramenta, foi implementada uma camada de inteligência de string (`.strip()` + `.startswith("#")`) para garantir que linhas comentadas e documentações explicativas não gerassem falsos alarmes para o time de desenvolvimento, mitigando a fadiga de alertas comuns em ferramentas de mercado.

---
*Construído com foco em evolução constante na trilha de Engenharia de Cibersegurança e Backend.*

## 🔮 Próximos Passos (Evolução do Projeto)

Este repositório marca apenas a **Fase 1** do laboratório. O objetivo é evoluir este scanner para torná-lo uma ferramenta de análise ultra robusta focada em segurança de rede, criptografia e infraestrutura backend, aprofundando os seguintes tópicos:

*   **Aprofundamento em SSL/TLS:** Expandir o motor para identificar bibliotecas de criptografia antigas ou vulneráveis (como o uso de SSL v3 ou TLS 1.0/1.1 em vez de TLS 1.2/1.3).
*   **Hardening de Conexões:** Criar assinaturas para detectar configurações fracas de Cifras (Cipher Suites) em servidores backend Java e Python.
*   **Validação de Certificados Customizados:** Implementar testes automatizados para checar se o backend valida corretamente cadeias de certificação (Root CAs) em ambientes internos.

