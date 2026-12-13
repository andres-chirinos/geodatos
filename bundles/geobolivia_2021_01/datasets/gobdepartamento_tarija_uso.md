---
type: "Dataset"
title: "Tarija - Uso Actual de la Tierra"
description: "Plan Departamental de Ordenamiento Territorial Tarija 2006 - 2025"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobDepartamento.Tarija_Uso"
    title: "Ítem archivado en Archive.org (geobolivia_GobDepartamento.Tarija_Uso)"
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
      es: "Tarija - Uso Actual de la Tierra"
    alt_label:
      - "GobDepartamento:Tarija_Uso"
      - "geobolivia_GobDepartamento.Tarija_Uso"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobDepartamento.Tarija_Uso/GobDepartamento:Tarija_Uso.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2847706
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Tarija - Uso Actual de la Tierra

Plan Departamental de Ordenamiento Territorial Tarija 2006 - 2025

## Ficha técnica

- **Capa original:** `GobDepartamento:Tarija_Uso`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobDepartamento.Tarija_Uso`](https://archive.org/details/geobolivia_GobDepartamento.Tarija_Uso)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobDepartamento.Tarija_Uso) (`https://archive.org/details/geobolivia_GobDepartamento.Tarija_Uso`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
