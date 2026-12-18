# Carta Gantt

Qué falta, quién lo hace y para cuándo, hasta la entrega del viernes 18/12.
Los responsables salen del Product Backlog (`docs/03_backlog.md`).
Cuando una tarea termina se le agrega `done`.

```mermaid
gantt
    title Viajes Aventura
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Diseño
    Unir documentos (Fuentealba) :done, doc, 2026-12-11, 2026-12-12
    section Sprint 1
    Base del proyecto (Bustos) :done, base, 2026-12-11, 2026-12-12
    Iniciar sesión (Bustos) :done, log, 2026-12-12, 2026-12-13
    Destinos (Leppe) :done, des, 2026-12-12, 2026-12-13
    Clientes (Fuentealba) :done, cli, 2026-12-12, 2026-12-13
    section Sprint 2
    Paquetes (Leppe y Bustos) :done, paq, 2026-12-13, 2026-12-14
    Reservas (Fuentealba y Bustos) :done, res, 2026-12-14, 2026-12-16
    section Entrega
    Pruebas e informe (todo el equipo) :active, inf, 2026-12-16, 2026-12-18
    Entrega y defensas :milestone, fin, 2026-12-18, 0d
```
