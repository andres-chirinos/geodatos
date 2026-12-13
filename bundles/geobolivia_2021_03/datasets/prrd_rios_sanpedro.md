---
type: "Dataset"
title: "Mapa de Rios - Municipio de San Pedro"
description: "Cartografía de ríos, publicados por el PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Rios_SanPedro"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Rios_SanPedro)"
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
      es: "Mapa de Rios - Municipio de San Pedro"
    alt_label:
      - "prrd:Rios_SanPedro"
      - "geobolivia_prrd.Rios_SanPedro"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Rios_SanPedro/prrd:Rios_SanPedro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 191028
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Rios - Municipio de San Pedro

Cartografía de ríos, publicados por el PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Rios_SanPedro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Rios_SanPedro`](https://archive.org/details/geobolivia_prrd.Rios_SanPedro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Rios_SanPedro) (`https://archive.org/details/geobolivia_prrd.Rios_SanPedro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
