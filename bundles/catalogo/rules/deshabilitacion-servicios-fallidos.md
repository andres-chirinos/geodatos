---
type: "Rule"
title: "Regla de Deshabilitación de Servicios Fallidos"
description: "Criterio operativo para marcar inactivos servicios WFS/WMS tras fallas reiteradas."
tags:
  - "rule"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "codigo-regla"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/actualizar.py"
    title: "Monitor de descubrimiento de geoservidores (descubrir/actualizar.py)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "generic"
  relations:
    - predicate: "skos:related"
      path: "/concepts/servicios-ogc-bolivia.md"
    - predicate: "skos:related"
      path: "/datasets/datasets-evaluados.md"
---

# Regla de Deshabilitación de Servicios Fallidos

El seguimiento de `fallas_wfs_90d` en `evaluar/datasets.csv` y los estados `wms`/`wfs` en `descubrir/directorio.json` permiten omitir temporalmente endpoints caídos o inestables sin perder el archivo histórico ya preservado en Archive.org.[^codigo-regla]

[^codigo-regla]: Monitor de descubrimiento de geoservidores (descubrir/actualizar.py) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/descubrir/actualizar.py`).
