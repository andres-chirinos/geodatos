---
type: "Dataset"
title: "Mapa de la Distribución de Precipitacion Promedio Anual - Municipio Sacaca"
description: "Cartografía isoyetas de precipitación media anual - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Isoyetas_prec_media_Sacaca"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Isoyetas_prec_media_Sacaca)"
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
      es: "Mapa de la Distribución de Precipitacion Promedio Anual - Municipio Sacaca"
    alt_label:
      - "prrd:Isoyetas_prec_media_Sacaca"
      - "geobolivia_prrd.Isoyetas_prec_media_Sacaca"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Isoyetas_prec_media_Sacaca/prrd:Isoyetas_prec_media_Sacaca.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 221984
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de la Distribución de Precipitacion Promedio Anual - Municipio Sacaca

Cartografía isoyetas de precipitación media anual - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Isoyetas_prec_media_Sacaca`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Isoyetas_prec_media_Sacaca`](https://archive.org/details/geobolivia_prrd.Isoyetas_prec_media_Sacaca)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Isoyetas_prec_media_Sacaca) (`https://archive.org/details/geobolivia_prrd.Isoyetas_prec_media_Sacaca`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
