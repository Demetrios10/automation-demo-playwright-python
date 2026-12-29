# Cadastro Web · Python + Playwright

Portfólio de automação com **Page Object Model**, cenários independentes e evidências por teste. A mesma suíte roda contra um formulário local independente ou contra o [Automation Demo Site](https://demo.automationtesting.in/Register.html).

## O que é testado

- Dados pessoais e seleção exclusiva de gênero.
- Marcação e desmarcação de vários hobbies.
- E-mail, telefone, campos obrigatórios e regras de senha.
- Confirmação de senha divergente e senha válida.
- Upload de foto fictícia e limpeza pelo botão Refresh.
- Cadastro completo: dados, idiomas, habilidade, dois seletores de país, nascimento, senha, foto e envio.

**Alvo local (padrão):** exige Chromium e inicia um servidor HTTP de teste na própria máquina. O formulário tem opções nativas, validações e prévia real do arquivo. O envio chega a uma página de confirmação, mas não cria contas nem comprova persistência ou disponibilidade do site público.

**Alvo externo:** registra falhas reais, sem preencher opções pelo teste, forçar navegação ou substituir a prévia. A suíte continua falhando se uma lista obrigatória vier vazia ou se a prévia de foto não funcionar.

## Executar no Windows / PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe -m pytest
```

Para acompanhar no navegador:

```powershell
.\.venv\Scripts\python.exe -m pytest --headed --slowmo 150
```

Para diagnosticar o site público explicitamente:

```powershell
.\.venv\Scripts\python.exe -m pytest --registration-target external
```

Só o cadastro completo (alvo local):

```powershell
.\.venv\Scripts\python.exe -m pytest -m complete --headed
```

Use Python 3.11 ou superior. Não é necessário ativar o ambiente virtual. No Linux/macOS, substitua o executável por `.venv/bin/python`.

## Organização

```text
pages/register_page.py     Seletores e ações do formulário
data/registration.py       Dados fictícios e e-mail único por execução
data/avatar.png            Imagem sintética para upload
tests/test_registration.py Cenários e expectativas
tests/demo_site/           Formulário local independente, sem serviços externos
conftest.py                Fixtures e coleta automática de evidências
evidencias/                Resultados publicados e novas execuções
docs/                     Plano de testes e limitações
```

O Page Object cuida da interface; os testes descrevem as verificações. Cada cenário começa com um contexto limpo. O Playwright usa esperas automáticas, sem pausas fixas. Campos de senha são mascarados nas capturas.

## Evidências e resultado

Cada execução gera `evidencias/execucoes/<data-hora>-<alvo>/<cenario>/`, com capturas PNG e `resultado.json` contendo o estado real: aprovado, falhou ou ignorado. A data usa o fuso de São Paulo. Novas execuções ficam fora do Git para evitar crescimento acidental do repositório.

Veja o [resultado da validação inicial](docs/RESULTADOS.md) e o [plano de testes](docs/PLANO-DE-TESTES.md).

No GitHub Actions, **Cadastro — regressão local** roda em pull requests, na `main` e sob demanda. **Cadastro — diagnóstico externo** é separado: roda às 06h29 de Brasília e sob demanda, publica seus próprios artefatos e fica vermelho se o site falhar, sem depender do resultado da regressão local.

## Revisão e manutenção

[Revisão de 16/11/2026](evidencias/REVISAO-2026-11-16.md): resultados, mudanças e pendências. Os resultados históricos são preservados; o estado de cada nova execução pode ser consultado na aba **Actions**.

[Guia de manutenção e qualidade](docs/GUIA-MANUTENCAO.md) — arquitetura, comandos de verificação e checklist de revisão.
