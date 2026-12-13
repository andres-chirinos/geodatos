---
type: "Dataset"
title: "Escenarios Deportivos XI Juegos Suramericanos Cochabamba 2018, Bolivia"
description: "Localiza los escenarios deportivos donde se realizaran los XI juegos suramericanos en la ciudad de Cochabamba del 26 de mayo al 08 de junio del presente año."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mddep.XI_juegos_sudamericanos_2018"
    title: "Ítem archivado en Archive.org (mddep.XI_juegos_sudamericanos_2018)"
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
      es: "Escenarios Deportivos XI Juegos Suramericanos Cochabamba 2018, Bolivia"
    alt_label:
      - "mddep:XI_juegos_sudamericanos_2018"
      - "mddep.XI_juegos_sudamericanos_2018"
  distributions:
    - ref: "https://archive.org/download/mddep.XI_juegos_sudamericanos_2018/mddep:XI_juegos_sudamericanos_2018.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15354
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Escenarios Deportivos XI Juegos Suramericanos Cochabamba 2018, Bolivia

Localiza los escenarios deportivos donde se realizaran los XI juegos suramericanos en la ciudad de Cochabamba del 26 de mayo al 08 de junio del presente año.

## Ficha técnica

- **Capa original:** `mddep:XI_juegos_sudamericanos_2018`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mddep.XI_juegos_sudamericanos_2018`](https://archive.org/details/mddep.XI_juegos_sudamericanos_2018)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mddep.XI_juegos_sudamericanos_2018) (`https://archive.org/details/mddep.XI_juegos_sudamericanos_2018`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
