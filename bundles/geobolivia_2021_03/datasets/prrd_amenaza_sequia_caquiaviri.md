---
type: "Dataset"
title: "Mapa de Amenza por Sequia - Municipio Caquiaviri"
description: "Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.amenaza_sequia_caquiaviri"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_caquiaviri)"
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
      es: "Mapa de Amenza por Sequia - Municipio Caquiaviri"
    alt_label:
      - "prrd:amenaza_sequia_caquiaviri"
      - "geobolivia_prrd.amenaza_sequia_caquiaviri"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.amenaza_sequia_caquiaviri/prrd:amenaza_sequia_caquiaviri.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 44163
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Amenza por Sequia - Municipio Caquiaviri

Cartografía de amenaza climática en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:amenaza_sequia_caquiaviri`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.amenaza_sequia_caquiaviri`](https://archive.org/details/geobolivia_prrd.amenaza_sequia_caquiaviri)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.amenaza_sequia_caquiaviri) (`https://archive.org/details/geobolivia_prrd.amenaza_sequia_caquiaviri`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
