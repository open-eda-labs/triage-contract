# Changelog

Formato baseado em Keep a Changelog; versões seguem semver.

## [0.1.0] - não lançada

### Adicionado para o CI fixer (ADR-0023)

- Evento `io.github.open-eda-labs.ci.failed`, com `source` `/github/<org>`, id `<owner/repo>:<run_id>:<run_attempt>` e `data` em `$defs.ciData` (repositório, execução, tentativa, workflow, commit, branch e início). O log fica atrás de `dataref`.
- Saída `kind: ci_fix` com o bloco `ci` (`reproduced`, `evidence`; `pr_number` e `patch_sha256` só com PR). PR aberto: `pr_opened`, com prompt e modelo. Não reproduziu: `no_change` com `reproduced: false`. Precisa de pessoa: `no_change` com `reproduced: true` e `escalate`.
- `docs/allowed-fields.md`: tabela da classe de dado dos campos do `ci.failed`, coberta pelo teste.

### Mudado

- Exemplos: o serviço passa de `demo-service` a `pay-query-ms` (o repositório foi renomeado). Os `rule_id` ficam, porque são chaves do registro do `triage-eval`.

### Adicionado

- `schemas/alert-event.yaml`: envelope CloudEvents 1.0 com `traceparent` e `dataref`; tipos `alert.firing`, `alert.resolved` e `vulnerability.detected`.
- `schemas/recommendation.yaml`: até 3 hipóteses com evidência estruturada, `not_enough_evidence`, ação sugerida, status (`recommended`, `pr_opened`, `no_change`, `failed`) e bloco `fix` do vuln fixer.
- Exemplos válidos e inválidos para os dois schemas e `tests/test_schemas.py`.
- `AGENTS.md` e skills `triage-recommendation` e `vuln-fix-maven`.
- CI com lint (workflow reutilizável da org) e pytest, com `timeout-minutes: 5` por job.
- Schemas e exemplos passam a ser YAML.
- `docs/allowed-fields.md`: classe de dado (D-42) de cada campo de `data` do alerta e se vai ao modelo; `tests/test_allowed_fields.py` garante que a tabela cobre o schema.
- README: seções "O que o schema não garante" e "Escolhas [P] a confirmar".

### Endurecido após revisão independente

- Todos os patterns fecham com `$(?!\n)`: `re.search` aceitava `\n` final antes de `$`. Teste anexa `\n` a cada string dos exemplos válidos.
- `safeText` barra também `\u000b`, `\u000c`, `\u0085`, `\u2028`, `\u2029`, `//` (URL relativa a protocolo), `tel:` e domínio seguido de caminho (`.tld/`). Domínio nu sem caminho fica com o publicador (texto puro, sem mrkdwn e sem unfurl).
- `identifier` e `eventId` sem `@` e `+` (e-mail é D2). Nenhum uso legítimo dependia deles; versões Maven com `+` continuam no pattern próprio de versão.
- `query_id` com pattern próprio, sem `..` e sem `@`.
- `rule_name` restrito a rótulo de até 64 caracteres, sem `:` nem `/`; faixa de letras acentuadas `À-ÖØ-öø-ÿ`, que exclui os sinais de multiplicação e divisão.
- `dataref` só com esquemas `s3` e `https`, sem porta e sem segmentos `.` ou `..`.
- `failure_reason` restrito por `kind`; `no_change` proíbe `patch_sha256` e `pr_number`.
- Teste garante que cada valor de `type` fecha `data` com `$ref` para um objeto fechado.
- Skill `vuln-fix-maven` lista o que o workflow preenche.
- Skills reescritas em inglês e enxugadas (menos de 500 tokens cada).
