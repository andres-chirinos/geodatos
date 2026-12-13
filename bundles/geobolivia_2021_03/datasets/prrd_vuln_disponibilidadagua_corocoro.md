---
type: "Dataset"
title: "Mapa de Vulnerabilidad de Disponibilidad de Agua - Municipio Coro Coro"
description: "Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.vuln_disponibilidadagua_corocoro"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.vuln_disponibilidadagua_corocoro)"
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
      es: "Mapa de Vulnerabilidad de Disponibilidad de Agua - Municipio Coro Coro"
    alt_label:
      - "prrd:vuln_disponibilidadagua_corocoro"
      - "geobolivia_prrd.vuln_disponibilidadagua_corocoro"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.vuln_disponibilidadagua_corocoro/prrd:vuln_disponibilidadagua_corocoro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 525194
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Vulnerabilidad de Disponibilidad de Agua - Municipio Coro Coro

Cartografía de vulnerabilidad en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:vuln_disponibilidadagua_corocoro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.vuln_disponibilidadagua_corocoro`](https://archive.org/details/geobolivia_prrd.vuln_disponibilidadagua_corocoro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.vuln_disponibilidadagua_corocoro) (`https://archive.org/details/geobolivia_prrd.vuln_disponibilidadagua_corocoro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
