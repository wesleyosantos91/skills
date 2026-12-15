# Análise entre serviços — [nome da operação]

Registre a regra que precisa sobreviver à falha, o resultado visível para o cliente e o prazo. Distinga fatos do projeto, hipóteses e decisões propostas. Remova itens que não se aplicam.

## Escolha

| Alternativa | Condição para funcionar | Garantia e limite | Custo ou falha introduzida | Fonte técnica |
| --- | --- | --- | --- | --- |
| Manter o fluxo atual | | | | |
| Alteração proposta | | | | |

Explique a escolha e a evidência que mudaria a recomendação. Se combinar padrões, identifique a falha que voltaria a ocorrer ao remover cada um. Diferencie a referência do padrão da documentação oficial que confirma as garantias do produto. Cite página, seção, versão aplicável e data. Registre garantias ainda sem confirmação e como verificá-las.

## Sequência observável

| Passo | Origem e destino | Chamada ou evento | Dono do estado | Momento da confirmação | Resultado para o cliente |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

## Recuperação

| Interrupção | Efeito que pode já ter ocorrido | Como confirmar | Repetição, compensação ou reconciliação | Responsável e sinal de alerta |
| --- | --- | --- | --- | --- |
| Resposta perdida após a gravação | | | | |
| Mensagem duplicada ou atrasada | | | | |
| Participante indisponível durante a recuperação | | | | |

## Evidência de aceitação

Descreva o estado inicial, a falha a induzir em ambiente de teste, a ação repetida, o resultado persistido esperado e como medi-lo. Identifique o que foi executado e o que segue como teste proposto. Para migrações, registre até quando é seguro voltar ao caminho anterior.
