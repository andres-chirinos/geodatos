---
type: "Dataset"
title: "Mapa de Riesgo por Inundacion - Municipio San Pedro"
description: "Cartografía de riesgo climático en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Riesgo_Inundacion_SanPedro"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Riesgo_Inundacion_SanPedro)"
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
      es: "Mapa de Riesgo por Inundacion - Municipio San Pedro"
    alt_label:
      - "prrd:Riesgo_Inundacion_SanPedro"
      - "geobolivia_prrd.Riesgo_Inundacion_SanPedro"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Riesgo_Inundacion_SanPedro/prrd:Riesgo_Inundacion_SanPedro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 89696
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Riesgo por Inundacion - Municipio San Pedro

Cartografía de riesgo climático en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Riesgo_Inundacion_SanPedro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Riesgo_Inundacion_SanPedro`](https://archive.org/details/geobolivia_prrd.Riesgo_Inundacion_SanPedro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Riesgo_Inundacion_SanPedro) (`https://archive.org/details/geobolivia_prrd.Riesgo_Inundacion_SanPedro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
