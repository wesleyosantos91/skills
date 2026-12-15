---
name: architecture-guard
description: >-
  Independente de stack; referência com regras ArchUnit para Java. Verifica se o
  código respeita a arquitetura decidida: organização de módulos e pacotes,
  direção das dependências, isolamento do domínio, controllers finos, acesso entre
  módulos e ausência de abstração especulativa, separando o que é checado por
  teste do que exige revisão manual. Use ao revisar a arquitetura de um PR ou
  diff, ao revisar mudança que cria pacote, módulo ou dependência nova, ao
  escrever, rodar ou interpretar regras ArchUnit ou Spring Modulith (inclusive
  regra que passou sem avaliar classes) ou ao adotar testes de arquitetura. Não
  use para escolher a arquitetura.
metadata:
  version: "1.0.0"
  author: "wesleyosantos91"
---

# Architecture Guard

## Objetivo

Manter o código coerente com as decisões arquiteturais **aceitas**, automatizando o que for verificável e declarando o restante como revisão manual.

## Contrato de entrada

| Entrada | Se ausente |
| --- | --- |
| ADRs com status aceito | Sem decisão aceita, verifique só a coerência com o padrão já dominante no código e registre a falta de decisão |
| Convenções de pacotes e regras de dependência do projeto | Infira do código existente e marque como inferência |
| Testes de arquitetura existentes (ArchUnit, import-linter, dependency-cruiser, regras de módulo) | Proponha os primeiros com `references/java-archunit.md` (Java) ou a ferramenta equivalente da stack |

Proposta de padrão (por feature, hexagonal, camadas) **não** é regra até virar decisão aceita. A arquitetura real prevalece até um ADR decidir migrar.

## Verificações

1. **Localização:** o código de negócio está na organização adotada; pacote compartilhado (`shared`, `common`) só com componentes realmente transversais.
2. **Direção das dependências:** conforme as regras adotadas (por exemplo, `api → service → domain`, `persistence → domain`); nenhuma dependência inversa nem ciclo.
3. **Domínio isolado:** regras de negócio sem dependência de HTTP, mensageria ou detalhes de persistência, na medida decidida.
4. **Controllers finos:** sem SQL, sem acesso direto a repositório, sem regra de negócio, sem coordenação transacional de várias operações.
5. **Persistência:** com a tecnologia aprovada; sem decisão de negócio; sem tecnologia nova sem decisão.
6. **Entre módulos ou features:** nenhum acesso ao repositório de outro módulo; comunicação por contrato explícito (API interna, evento).
7. **YAGNI:** nenhum pacote vazio, interface com implementação única sem motivo, nem portas, casos de uso ou adaptadores criados "por padrão".

## Fluxo de execução

1. Liste as decisões aceitas e as regras derivadas delas.
2. Rode os testes de arquitetura do projeto e leia o relatório.
3. Faça a revisão manual dos itens não cobertos por teste (normalmente 1, 4, 5 e 7).
4. Classifique: violação confirmada, suspeita, regra N/A (sem classes elegíveis) e regra ausente.
5. Para regra aceita e verificável que ainda não tem teste, proponha o teste.

## Regras de decisão

- Regra sem classes elegíveis é N/A, não aprovação (em ArchUnit, `allowEmptyShould(true)`).
- Violação de regra aceita é defeito: corrija o código ou proponha revisar a decisão.
- Regra de tecnologia (por exemplo, proibir JPA) só existe depois de decisão aceita que a defina.

## Restrições

- Nunca adicione, remova ou afrouxe uma regra para obter aprovação.
- Se a solução exigir violar regra aceita, trocar tecnologia ou mudar fronteiras: pare, descreva a contradição e peça decisão; um ADR novo só é redigido com autorização e nunca é aceito pelo agente.

## Contrato de saída

| Verificação | Automática ou manual | Resultado | Evidência |
| --- | --- | --- | --- |

Mais: violações com arquivo e linha, regras N/A, regras propostas e decisões pendentes.

## Referências

| Arquivo | Carregar quando |
| --- | --- |
| `references/java-archunit.md` | Projeto Java: regras ArchUnit, execução e interpretação |
