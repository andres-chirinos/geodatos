---
type: "Dataset"
title: "Mapa de Zonificación Agroecológica Ganadera de Chuquisaca"
description: "Zonificación Agroecologica ganadera (PLUS)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobDepartamento.zae_gan"
    title: "Ítem archivado en Archive.org (geobolivia_GobDepartamento.zae_gan)"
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
      es: "Mapa de Zonificación Agroecológica Ganadera de Chuquisaca"
    alt_label:
      - "GobDepartamento:zae_gan"
      - "geobolivia_GobDepartamento.zae_gan"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobDepartamento.zae_gan/GobDepartamento:zae_gan.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 754454
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Zonificación Agroecológica Ganadera de Chuquisaca

Zonificación Agroecologica ganadera (PLUS)

## Ficha técnica

- **Capa original:** `GobDepartamento:zae_gan`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobDepartamento.zae_gan`](https://archive.org/details/geobolivia_GobDepartamento.zae_gan)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobDepartamento.zae_gan) (`https://archive.org/details/geobolivia_GobDepartamento.zae_gan`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
