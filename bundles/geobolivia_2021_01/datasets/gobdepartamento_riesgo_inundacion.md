---
type: "Dataset"
title: "Santa Cruz - Riesgo de Inundacion"
description: "Publicado por el Gobierno departamental de Santa Cruz"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobDepartamento.Riesgo_Inundacion"
    title: "Ítem archivado en Archive.org (geobolivia_GobDepartamento.Riesgo_Inundacion)"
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
      es: "Santa Cruz - Riesgo de Inundacion"
    alt_label:
      - "GobDepartamento:Riesgo_Inundacion"
      - "geobolivia_GobDepartamento.Riesgo_Inundacion"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobDepartamento.Riesgo_Inundacion/GobDepartamento:Riesgo_Inundacion.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13542488
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Santa Cruz - Riesgo de Inundacion

Publicado por el Gobierno departamental de Santa Cruz

## Ficha técnica

- **Capa original:** `GobDepartamento:Riesgo_Inundacion`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobDepartamento.Riesgo_Inundacion`](https://archive.org/details/geobolivia_GobDepartamento.Riesgo_Inundacion)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobDepartamento.Riesgo_Inundacion) (`https://archive.org/details/geobolivia_GobDepartamento.Riesgo_Inundacion`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
