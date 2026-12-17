<p align="center"><img src="assets/demo.gif" alt="ARA 1278 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1278 logo" width="120"></p>

# ARA 1278 — Assistente de Treinamento Interno

**Inscrições, lembretes e certificados enfileirados automaticamente — local e privado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1278/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1278 automatiza tarefas repetitivas de treinamento interno: enfileira certificados de quem concluiu, lembretes para quem travou ou está perto do prazo e confirmações de inscrição, cada um com rascunho de mensagem pronto para enviar.

- Interface trilíngue EN (padrão) / PT / ES com seletor visível e preferência salva (localStorage)
- Dashboard escuro premium com paleta e layout próprios
- CLI + API JSON local, demo offline determinística, gráfico SVG gerado pelo próprio código
- Só biblioteca padrão, zero dependências, sem rede externa, sem telemetria

## Interface

![ARA 1278](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar localmente

Python, standard library only. No external dependencies.

```bash
./bin/ara1278 demo
./bin/ara1278 automate exemplo/alunos.json
./bin/ara1278 grafico assets/grafico.svg
./bin/ara1278 serve   # http://127.0.0.1:12780
make check
```

Demo output (deterministic, fictional data, reference date 2026-12-17):

```text
ARA 1278 — Internal Training Assistant (reference date 2026-12-17)
learners=6 certificates=2 reminders=2 enrollments=1
- [alert] Bruno Lima — Data Privacy — reminder queued (45% done, due in 2d) — draft: 'Hi Bruno Lima, Data Privacy is due in 2 days; you are at 45%.' (score 45.0)
- [alert] Elisa Rocha — Customer Care — reminder queued (80% done, due in 1d) — draft: 'Hi Elisa Rocha, Customer Care is due in 1 days; you are at 80%.' (score 80.0)
- [warn] Carla Mendes — Spreadsheets — enrollment to confirm — draft: 'Hi Carla Mendes, confirm your enrollment in Spreadsheets (starts soon, due in 14d).' (score 0.0)
- [ok] Fabio Nunes — Project Planning — on track (20% done, due in 21d); no message needed (score 20.0)
- [ok] Ana Souza — Workplace Safety — certificate ready — draft: 'Congratulations Ana Souza, your Workplace Safety certificate is ready.' (score 100.0)
- [ok] Diego Prado — Secure Coding — certificate ready — draft: 'Congratulations Diego Prado, your Secure Coding certificate is ready.' (score 100.0)
```

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1278","porta":12780}`
- `GET /api/demo` → demo result as JSON (`summary` + `items`)
- `POST /api/automate` with JSON like `exemplo/alunos.json` → same result shape
- `GET /` → trilingual page (EN default, PT, ES; preference saved in localStorage)

## Testes

```bash
make check   # tests + deterministic chart diff + demo + example
```

Tests cover the core logic, the three languages (same i18n key set in EN/PT/ES, selector, EN default, localStorage) and that the three READMEs exist and link to each other.

## Privacidade

Tudo roda na sua máquina: o servidor escuta só em `127.0.0.1:12780`, sem CDN, sem telemetria e nenhum dado sai do computador. Dados de pessoas/treinamento colados ficam no processo local.

## Limites honestos

É um organizador local baseado apenas nos dados que você fornece. Não substitui seu LMS, registros de RH, controle de conformidade ou julgamento profissional. Confira nomes, prazos e conclusões nos sistemas oficiais antes de emitir certificados ou reportar números.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
