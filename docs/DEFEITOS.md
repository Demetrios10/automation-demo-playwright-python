# Problemas observados no site

## CAD-001 · País obrigatório sem opções

1. Abrir o formulário e preencher os dados pessoais.
2. Selecionar hobbies, idiomas, habilidade, nascimento e o país no componente de busca.
3. Verificar o campo obrigatório **Country**, que é diferente de **Select Country**.

Esperado: opções válidas disponíveis para preencher o campo obrigatório e enviar o formulário.

Observado: o seletor `#countries` oferece somente o item vazio “Select Country”. O segundo seletor (`#country`) funciona, mas não preenche o primeiro.

Impacto: o cadastro completo não pode avançar. O cenário `test_cadastro_completo` falha com `SiteDependencyError`, preservando a tela preenchida e a descrição da dependência. O teste não modifica a página para contornar a validação.

## CAD-002 · Foto selecionada sem prévia

1. Abrir o formulário.
2. Selecionar o arquivo sintético `data/avatar.png` no campo Photo.

Esperado: a imagem de prévia refletir o arquivo escolhido.

Observado: o campo recebe um arquivo, mas `#imagetrgt` continua apontando para `original.png`.

Impacto: falha na prévia da foto. A seleção do arquivo é verificada por um teste separado e pode passar enquanto a prévia falha.

Estas observações se referem à execução histórica documentada em [RESULTADOS.md](RESULTADOS.md). Uma correção no site deve ser verificada por nova execução, sem alterar as expectativas para produzir aprovação artificial.

## Revalidação de 25–26/12/2026

- [Diagnóstico externo de 25/12](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/51816480100): 20 testes aprovados e 2 falhas, reproduzindo CAD-001 e CAD-002. A seleção do arquivo passou, mas a origem da prévia permaneceu `original.png` durante as esperas; não houve atualização para o conteúdo da foto.
- Na revisão de 26/12, o seletor obrigatório `#countries` permaneceu apenas com o placeholder vazio após a página externa carregar; outras listas do formulário estavam preenchidas.
- [Regressão local](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/49118794677): 22 testes de navegador aprovados. Este resultado comprova a execução em ambiente controlado, não a disponibilidade da demonstração pública.

As falhas externas foram mantidas como evidência, sem flexibilizar os asserts nem alterar o site de terceiros. A correção depende do mantenedor da demonstração pública.


## CAD-003 · Lista de idiomas intermitente

- [Diagnóstico externo de 26/12](https://github.com/Demetrios10/automation-demo-playwright-python/actions/runs/51970546567): 19 casos aprovados e 3 falhas, incluindo CAD-001, CAD-002 e a ausência da lista de idiomas no tempo de espera.
- O Page Object foi ajustado para abrir o componente antes de esperar pela opção solicitada, inclusive quando a lista é criada sob demanda. Uma opção realmente indisponível continua gerando erro; a seleção não é simulada.
- A prévia de foto e o campo Country continuam com as expectativas originais. Não são falhas que possam ser corrigidas modificando uma página de terceiros dentro da automação.
