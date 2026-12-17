<p align="center"><img src="assets/demo.gif" alt="ARA 1278 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1278 logo" width="120"></p>

# ARA 1278 — Asistente de Capacitación Interna

**Inscripciones, recordatorios y certificados en cola automáticamente — local y privado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1278/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1278 automatiza tareas repetitivas de capacitación interna: pone en cola certificados de quienes finalizaron, recordatorios para quienes se estancaron o están cerca del plazo y confirmaciones de inscripción, cada uno con un borrador de mensaje listo para enviar.

- Interfaz trilingüe EN (predeterminado) / PT / ES con selector visible y preferencia guardada (localStorage)
- Panel oscuro premium con paleta y diseño propios
- CLI + API JSON local, demo sin conexión determinista, gráfico SVG generado por el propio código
- Solo biblioteca estándar, cero dependencias, sin red externa, sin telemetría

## Interfaz

![ARA 1278](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo localmente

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

## Pruebas

```bash
make check   # tests + deterministic chart diff + demo + example
```

Tests cover the core logic, the three languages (same i18n key set in EN/PT/ES, selector, EN default, localStorage) and that the three READMEs exist and link to each other.

## Privacidad

Todo se ejecuta en tu máquina: el servidor escucha solo en `127.0.0.1:12780`, sin CDN, sin telemetría y ningún dato sale de la computadora. Los datos de personas/capacitación pegados quedan en el proceso local.

## Límites honestos

Es un organizador local basado solo en los datos que aportas. No sustituye tu LMS, registros de RR. HH., control de cumplimiento ni el juicio profesional. Verifica nombres, plazos y finalizaciones en los sistemas oficiales antes de emitir certificados o reportar cifras.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
