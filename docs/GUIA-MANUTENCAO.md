# Guia de manutenção e qualidade

## Responsabilidades e arquitetura

`data/` concentra a massa sintética imutável; `pages/` concentra ações do formulário; `tests/demo_site/` é a fixture local; `tests/` valida o fluxo e `quality_tests/` os auxiliares.

## Verificação antes de enviar alterações

Execute na raiz do projeto, em um ambiente isolado. Consulte o README para a instalação e a suíte completa.

```bash
python -m pip install -r requirements.txt
python -m pytest -q quality_tests
```

A execução rápida não substitui os testes de integração/E2E definidos nos workflows. Confira o resultado e os artefatos da revisão no GitHub Actions.

## Riscos específicos

A demo externa pode deixar de fornecer países, idiomas ou outras opções. Valide dependências antes de alterar o formulário; não mascare falhas com valores fictícios injetados no site externo.

## Checklist de revisão

- [ ] Nomes claros e funções com uma responsabilidade; preservar contratos públicos e a arquitetura existente.
- [ ] Cobrir o comportamento alterado com testes determinísticos, incluindo caso negativo ou de fronteira quando aplicável.
- [ ] Evitar código duplicado, dependências desnecessárias e dados sensíveis em código, logs ou relatórios.
- [ ] Atualizar configuração/documentação quando a execução mudar; preservar evidências históricas.
- [ ] Revisar o diff e verificar todos os checks aplicáveis antes do merge. Não tratar validação parcial como aprovação da suíte completa.
