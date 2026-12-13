---
type: "Dataset"
title: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia, 2016"
description: "Identificación de elevaciones en metros sobre el nivel del mar (m.s.n.m) a nivel nacional, 2016"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/igm.COTAS"
    title: "Ítem archivado en Archive.org (igm.COTAS)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia, 2016"
    alt_label:
      - "igm:COTAS"
      - "igm.COTAS"
  distributions:
    - ref: "https://archive.org/download/igm.COTAS/igm:COTAS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 144308
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Elevaciones (m.s.n.m) del Estado Plurinacional de Bolivia, 2016

Identificación de elevaciones en metros sobre el nivel del mar (m.s.n.m) a nivel nacional, 2016

## Ficha técnica

- **Capa original:** `igm:COTAS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`igm.COTAS`](https://archive.org/details/igm.COTAS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (igm.COTAS) (`https://archive.org/details/igm.COTAS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
