🛡️ Motor SAST Customizado & Pipeline DevSecOps

Projeto educacional desenvolvido para compreender, na prática, como funciona a integração de um scanner SAST em uma pipeline CI/CD utilizando GitHub Actions.

⚠️ Este projeto possui finalidade exclusivamente educacional e representa a primeira etapa dos meus estudos em Application Security (AppSec), DevSecOps e análise estática de código.

🎯 Por que comecei por este projeto?

Antes de estudar profundamente a arquitetura de um scanner SAST, decidi entender como funciona o fluxo completo de uma pipeline de segurança.

Meu objetivo era responder perguntas como:

Como um scanner SAST é executado em uma pipeline?
Como uma vulnerabilidade pode interromper uma esteira CI/CD?
Como o GitHub Actions automatiza esse processo?
Como funciona um Security Gate?

Compreender esse fluxo me ajudou a criar uma base antes de aprofundar conceitos mais avançados de análise estática.

🚀 O que foi desenvolvido

Durante este projeto implementei um scanner simples em Python capaz de:

analisar um arquivo de código-fonte;
identificar o uso de verify=False;
ignorar linhas comentadas para reduzir falsos positivos básicos;
interromper a execução da pipeline utilizando sys.exit(1) quando a vulnerabilidade é encontrada.

A análise foi integrada ao GitHub Actions, simulando uma etapa de validação em uma pipeline DevSecOps.

🔐 Vulnerabilidade utilizada

Como primeiro estudo, escolhi trabalhar com o uso de:

verify=False

Essa configuração desabilita a validação de certificados SSL/TLS e é utilizada como exemplo de uma configuração insegura relacionada à OWASP Top 10 – A02:2021 (Cryptographic Failures).

Esse cenário foi utilizado apenas como laboratório para compreender o funcionamento da esteira e da integração do scanner.

📚 Conceitos praticados

Durante este projeto estudei principalmente:

Pipeline CI/CD
GitHub Actions
Execução automática por commit
Scanner SAST simples
Security Gate (sys.exit(1))
verify=False
Noções de SSL/TLS
Conceito de falso positivo

📂 Estrutura do Projeto

desafio-sast/

├── .github/
│   └── workflows/
├── README.md
├── codigo_vulneravel.py
└── meu_sast.py

🚧 Evolução

Este projeto representa a primeira etapa da minha jornada em AppSec.

Após compreender o funcionamento de uma pipeline DevSecOps, iniciei um novo estudo com foco na arquitetura interna de scanners SAST, incluindo modularização, sistema de regras, Findings, CWE, relatórios e organização do código.

👩‍💻 Sobre mim

Sou formada em Desenvolvimento Back-End e possuo MBA em Cybersecurity & Cybercrime.

Desenvolvo projetos práticos para transformar conceitos em experiência, buscando compreender como aplicações podem ser desenvolvidas e protegidas desde as primeiras etapas do ciclo de desenvolvimento.

Meu objetivo é atuar nas áreas de:

Segurança da Informação
Application Security (AppSec)
DevSecOps
Desenvolvimento Seguro
