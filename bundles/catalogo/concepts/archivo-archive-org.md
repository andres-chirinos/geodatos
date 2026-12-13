---
type: "Concept"
title: "Preservación en Archive.org"
description: "Estrategia de preservación a largo plazo de datos vectoriales en ítems públicos de Internet Archive."
tags:
  - "concept"
  - "geodatos"
  - "bolivia"
  - "TLP:CLEAR"
sources:
  - id: "fuente-repo"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/README.md"
    title: "Documentación del módulo de archivado"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-12-12T00:00:00Z"
x-odkn:
  class: "generic"
  labels:
    pref_label:
      es: "Preservación en Archive.org"
    alt_label:
      - "Internet Archive"
      - "archive_item"
  relations:
    - predicate: "skos:broader"
      path: "/concepts/datos-geograficos-bolivia.md"
    - predicate: "skos:related"
      path: "/datasets/paquetes-archivados.md"
---

# Preservación en Archive.org

Los artefactos pesados (`dataset.geoparquet`, `dataset.geojson`, `dataset.pmtiles`) se preservan en ítems públicos de Archive.org mientras el repositorio Git mantiene metadatos livianos, esquemas y bundles ODKN verificables.[^fuente-repo]

[^fuente-repo]: Documentación del módulo de archivado (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/README.md`).
