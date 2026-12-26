# Campos permitidos do alerta

Quais campos de `data` do evento `alert.firing` e `alert.resolved` (`$defs.alertData` em `schemas/alert-event.yaml`) vão ao modelo. A classe de dado segue o D-42 (D0 a D3, ver `AGENTS.md`). Pela ADR-0011, identificadores de código (nomes de serviço, ambiente, regra e métrica) são D0: só dado pessoal ou de cliente exige anonimização. `rule_name` fica fora do modelo por ser texto do emissor, superfície de injeção (D-44); a regra é identificada por `rule_id`.

| Campo | Classe | Vai ao modelo | Motivo |
|---|---|---|---|
| `service` | D0 | sim | identificador de código (ADR-0011) |
| `environment` | D0 | sim | identificador de código (ADR-0011) |
| `rule_id` | D0 | sim | identificador de código; escolhe as consultas fixas de evidência (D-06) |
| `rule_name` | D0 | não | texto do emissor, superfície de injeção (D-44) |
| `fingerprint` | D0 | sim | identificador de código (ADR-0011); chave estável da regra mais série |
| `severity` | D0 | sim | enum fechado |
| `metric` | D0 | sim | nome de métrica, identificador de código (ADR-0011) |
| `observed_value` | D0 | sim | número de métrica, sem payload |
| `threshold` | D0 | sim | número de configuração da regra |
| `unit` | D0 | sim | unidade curta, padrão fechado |
| `starts_at` | D0 | sim | timestamp operacional |
| `ends_at` | D0 | sim | timestamp operacional |

## Campos do evento de CI

Campos de `data` do evento `ci.failed` (`$defs.ciData`, ADR-0023). São todos identificadores de código ou números do GitHub, D0 pela ADR-0011. O log do job não está aqui: fica atrás de `dataref`, vai ao modelo do `fix` só como trecho e é texto não confiável, num passo sem credencial do GitHub.

| Campo | Classe | Vai ao modelo | Motivo |
|---|---|---|---|
| `repository` | D0 | sim | identificador de código (ADR-0011) |
| `run_id` | D0 | sim | número da execução no GitHub |
| `run_attempt` | D0 | sim | número da tentativa |
| `workflow` | D0 | sim | caminho do arquivo do workflow, identificador de código |
| `head_sha` | D0 | sim | commit, identificador de código |
| `head_branch` | D0 | sim | nome da branch, identificador de código (ADR-0011) |
| `started_at` | D0 | sim | timestamp operacional |
