# Evolução por gargalo

Use este guia quando o sistema precisar atender mais carga ou quando o desenho já trouxer componentes de escala sem uma justificativa. Os exemplos são hipotéticos. Fontes oficiais consultadas em 14/12/2026.

## Parta do menor desenho viável

Desenhe o caminho completo, identifique a primeira restrição e detalhe o componente que pode violar a meta. Compare uma mudança por vez com o desenho atual. Siga a [orientação de teste de carga da AWS](https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/perf_process_culture_load_test.html) para definir uma distribuição representativa de requisições e medir quando o sistema deixa de cumprir o objetivo.

| Sinal observado | Mudança a comparar com o desenho atual | Resultado que enfraquece a hipótese |
| --- | --- | --- |
| A aplicação esgota CPU enquanto o banco mantém folga | Otimizar o trecho caro ou [distribuir requisições entre instâncias](https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/what-is-load-balancing.html). Identifique estado de sessão local e limites de conexões. | Mais instâncias elevam a espera no banco sem aumentar as conclusões por segundo. |
| Muitos clientes pedem os mesmos arquivos públicos | Usar [cache na borda de uma CDN](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/HowCloudFrontWorks.html). Defina validade e [chave de cache](https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/understanding-the-cache-key.html) por representação. | Chaves distintas para conteúdo equivalente reduzem os acertos. Respostas personalizadas compartilhadas entre usuários invalidam o desenho. |
| Consultas pressionam o banco principal | Ajustar a consulta ou direcionar leituras tolerantes a atraso para réplicas. No [Amazon RDS](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html), confira a replicação assíncrona e as particularidades do mecanismo escolhido. | A defasagem ultrapassa o limite do leitor ou a saturação vem das escritas. |
| Um grupo de clientes afeta a disponibilidade dos demais | Comparar limites por cliente com [Deployment Stamps](https://learn.microsoft.com/en-us/azure/architecture/patterns/deployment-stamp), conjuntos independentes de aplicação e dados que atendem grupos de clientes. | Uma dependência comum ainda propaga a falha ou o custo de roteamento e migração supera o benefício de isolamento. |

Se o caminho atual atende à meta com a margem acordada, registre o sinal que levaria a reabrir a decisão.

## Exemplo de catálogo durante uma campanha

Suponha um pico de 1.000 requisições/s, com 800 leituras de imagens públicas versionadas e 200 consultas personalizadas. O objetivo é limitar a demanda na origem a 400 requisições/s. A equipe ainda precisa demonstrar que a origem sustenta essa taxa com a mistura de tráfego que sobrar.

Considere que cada falta na CDN gere uma consulta à origem, sem revalidações, agrupamento de solicitações ou novas tentativas. As consultas personalizadas vão sempre à origem. Para uma taxa de acerto `h` entre as imagens, a demanda na origem é `200 + 800 × (1 − h)` requisições/s.

| Cenário | Acerto nas imagens | Demanda na origem | Decisão a testar |
| --- | --- | --- | --- |
| Cache preenchido | 90% | 280/s | Verificar a latência e os erros das consultas personalizadas. |
| Limite calculado | 75% | 400/s | O tráfego atinge o teto. Medir a margem necessária. |
| Nova versão de todas as imagens, cache vazio | 0% | 1.000/s | Comparar publicação gradual e capacidade temporária na origem. |

**Critério de decisão.** Repita o pico com cache preenchido e vazio. Meça acertos por tipo de objeto, tráfego na origem, bytes transferidos, saturação e latência por operação. Se as imagens ficarem rápidas e as consultas personalizadas continuarem fora da meta, investigue as consultas antes de ampliar a CDN. A taxa de acerto sozinha não comprova o SLO.

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Qual desenho atende a uma jornada semelhante? | [AWS Architecture Center, exemplos e diagramas](https://aws.amazon.com/architecture/) e [Google Cloud Architecture Center, topologias](https://docs.cloud.google.com/architecture) |
| Como verificar uma hipótese de capacidade? | [AWS Well-Architected, PERF05-BP04](https://docs.aws.amazon.com/wellarchitected/latest/performance-efficiency-pillar/perf_process_culture_load_test.html) |
| Como isolar carga, particionar dados ou limitar demanda? | [Azure Architecture Center, catálogo de padrões](https://learn.microsoft.com/en-us/azure/architecture/patterns/) |
