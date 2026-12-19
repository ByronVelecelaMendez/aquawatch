# AquaWatch

Motor funcional de monitoreo y alertas para piscinas camaroneras.
Proyecto integrador de Programación Funcional (UPSE – FACSISTEL), Unidad 5.

**Autor:** Byron Andrés Velecela Méndez

## Arquitectura

- `src/core/`: núcleo funcional (datos inmutables y funciones puras, sin I/O).
- `src/shell/`: capa imperativa (lectura de archivos, consola, asyncio).
- `src/utils/`: decoradores funcionales.
- `data/`: muestra de 10 registros y generador de 50.000 lecturas simuladas.
- `tests/`: pruebas unitarias y basadas en propiedades.
- `docs/`: entregables en PDF.

## Requisitos

Python 3.10 o superior.

```bash
pip install -r requirements.txt
```

## Uso

```bash
python -m data.generador   # genera los CSV simulados
python -m src.shell.main   # ejecuta el sistema
python -m pytest           # ejecuta las pruebas
```
