---
type: "Concept"
title: "Teselas Vectoriales PMTiles"
description: "Archivo único de teselas vectoriales (`dataset.pmtiles`) optimizado para visualización web sin servidor de mapas."
tags:
  - "concept"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "fuente-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/pmtiles.py"
    title: "Módulo de generación PMTiles en geodatos"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-13T00:00:00Z"
x-odkn:
  class: "generic"
  labels:
    pref_label:
      es: "Teselas Vectoriales PMTiles"
    alt_label:
      - "PMTiles"
      - "dataset.pmtiles"
  relations:
    - predicate: "skos:broader"
      path: "/concepts/datos-geograficos-bolivia.md"
    - predicate: "skos:related"
      path: "/rules/generacion-pmtiles.md"
---

# Teselas Vectoriales PMTiles

Formato de archivo único que permite lectura por rangos HTTP directamente desde Archive.org para visualizar capas vectoriales grandes en navegadores web.[^fuente-repo]

[^fuente-repo]: Módulo de generación PMTiles en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/pmtiles.py`).
