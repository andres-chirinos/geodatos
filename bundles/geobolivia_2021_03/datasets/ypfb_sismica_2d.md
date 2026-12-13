---
type: "Dataset"
title: "Líneas Sísmicas 2D YPFB, Bolivia"
description: "Localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ypfb.sismica_2D"
    title: "Ítem archivado en Archive.org (geobolivia_ypfb.sismica_2D)"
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
      es: "Líneas Sísmicas 2D YPFB, Bolivia"
    alt_label:
      - "ypfb:sismica_2D"
      - "geobolivia_ypfb.sismica_2D"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ypfb.sismica_2D/ypfb:sismica_2D.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1034806
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Líneas Sísmicas 2D YPFB, Bolivia

Localización de Líneas Sísmica 2D recopiladas de la base de datos histórico del Sistema Catastro Hidrocarburífero del Estado Plurinacional de Bolivia. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `ypfb:sismica_2D`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ypfb.sismica_2D`](https://archive.org/details/geobolivia_ypfb.sismica_2D)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ypfb.sismica_2D) (`https://archive.org/details/geobolivia_ypfb.sismica_2D`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
