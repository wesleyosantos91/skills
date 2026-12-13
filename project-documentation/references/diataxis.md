# Diátaxis

Documentação oficial: https://diataxis.fr/

| Categoria | Serve para | Forma | Não deve |
| --- | --- | --- | --- |
| Tutorial | Aprender fazendo | Percurso guiado com resultado verificável no fim | Explicar teoria em excesso ou oferecer alternativas |
| How-to | Concluir uma tarefa | Passos objetivos, pré-requisitos, validação | Ensinar do zero |
| Referência | Consultar fatos | Contratos, parâmetros, formatos, estrutura estável | Conter opinião ou passo a passo |
| Explicação | Entender o porquê | Contexto, mecanismo, alternativas, trade-offs | Virar instrução |

## Estrutura sugerida

```text
docs/
├── tutorials/
├── how-to/
├── reference/
├── explanation/
└── adr/
```

Preserve a estrutura existente do projeto; use as categorias para decidir onde cada conteúdo entra, sem migrar documentos aprovados sem necessidade.

## Estilo

- Frases curtas, voz ativa, segunda pessoa no how-to ("execute", "configure").
- Identificadores, comandos e nomes de API em código (`assim`), sem tradução.
- Um exemplo completo e funcional vale mais que vários fragmentos.
- Datas e versões explícitas quando o conteúdo depender delas.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Modelo Diátaxis | https://diataxis.fr/ |
| Estilo de escrita técnica | Google developer documentation style guide: https://developers.google.com/style |
| Changelog | Keep a Changelog: https://keepachangelog.com/ |
| Versionamento | Semantic Versioning: https://semver.org/ |
| Diagramas Mermaid renderizados no GitHub | https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams e https://mermaid.js.org/ |
