---
type: "Dataset"
title: "Áreas Protegidas Municipales de Bolivia, 2015"
description: "Identifica zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_sernap.areas_protegidas_municipales042015"
    title: "Ítem archivado en Archive.org (geobolivia_sernap.areas_protegidas_municipales042015)"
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
      es: "Áreas Protegidas Municipales de Bolivia, 2015"
    alt_label:
      - "sernap:areas_protegidas_municipales042015"
      - "geobolivia_sernap.areas_protegidas_municipales042015"
  distributions:
    - ref: "https://archive.org/download/geobolivia_sernap.areas_protegidas_municipales042015/sernap:areas_protegidas_municipales042015.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 491077
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Áreas Protegidas Municipales de Bolivia, 2015

Identifica zonas geográficas con valores de diversidad biológica y recursos culturales asociados, ubicados dentro de la jurisdicción territorial municipal y declaradas bajo protección perpetua mediante Ordenanza Municipal. Elaborado por el Servicio Nacional de Áreas Protegidas (SERNAP) con datos de categoría, nombre y base legal, actualizados al 28 de abril de 2015 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `sernap:areas_protegidas_municipales042015`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_sernap.areas_protegidas_municipales042015`](https://archive.org/details/geobolivia_sernap.areas_protegidas_municipales042015)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_sernap.areas_protegidas_municipales042015) (`https://archive.org/details/geobolivia_sernap.areas_protegidas_municipales042015`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
