# Testes de carga com k6

Documentação oficial: https://grafana.com/docs/k6/latest/

## Cenário

```javascript
import http from 'k6/http';
import { check } from 'k6';

const BASE_URL = __ENV.BASE_URL;

export const options = {
  scenarios: {
    stress: {
      executor: 'ramping-arrival-rate',
      startRate: 50, timeUnit: '1s',
      preAllocatedVUs: 100, maxVUs: 1000,
      stages: [
        { target: 100, duration: '2m' },
        { target: 200, duration: '2m' },
        { target: 400, duration: '2m' },
      ],
    },
  },
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<300'],   // critério do protocolo, nunca inventado
  },
};

export default function () {
  const res = http.get(`${BASE_URL}/api/v1/accounts/1`);
  check(res, { 'status 200': (r) => r.status === 200 });
}
```

- Executor de taxa de chegada (`*-arrival-rate`) mede o sistema sob carga aberta; executores por VUs fecham o laço e escondem a saturação (coordinated omission).
- **Confira `dropped_iterations`:** se o k6 não tiver VUs livres para manter a taxa, ele descarta iterações e a carga real fica menor que a planejada. Valor acima de zero invalida o degrau; aumente `maxVUs` ou registre a saturação do gerador. Um threshold `dropped_iterations: ['count==0']` torna isso explícito.
- `BASE_URL` por variável de ambiente; sem credenciais no script.
- Thresholds vêm do critério definido antes da execução.
- Rode o gerador de carga fora do contêiner medido e confira que ele próprio não é o gargalo.

## Execução e saída

```bash
k6 run -e BASE_URL=http://localhost:8080 --summary-export=target/performance/stress.json k6/stress.js
```

Guarde o resumo (para formato próprio, a documentação do k6 recomenda `handleSummary()`) e, para análise detalhada, exporte as métricas (`--out json=...` ou para o backend de métricas do projeto).

## Onde buscar quando esta referência não cobre

| Dúvida | Fonte oficial |
| --- | --- |
| Executores e cenários | https://grafana.com/docs/k6/latest/using-k6/scenarios/executors/ |
| Métricas embutidas (`dropped_iterations`, `http_req_*`) | https://grafana.com/docs/k6/latest/using-k6/metrics/reference/ |
| Thresholds | https://grafana.com/docs/k6/latest/using-k6/thresholds/ |
| Resumo customizado (`handleSummary`) | https://grafana.com/docs/k6/latest/results-output/end-of-test/custom-summary/ |
