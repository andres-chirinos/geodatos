---
type: "Dataset"
title: "Redes de Salud 2012"
description: "Ubicación y áreas de cobertura de las redes de salud a nivel nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_msyd.RedesDeSalud"
    title: "Ítem archivado en Archive.org (geobolivia_msyd.RedesDeSalud)"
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
      es: "Redes de Salud 2012"
    alt_label:
      - "msyd:RedesDeSalud"
      - "geobolivia_msyd.RedesDeSalud"
  distributions:
    - ref: "https://archive.org/download/geobolivia_msyd.RedesDeSalud/msyd:RedesDeSalud.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13291554
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Redes de Salud 2012

Ubicación y áreas de cobertura de las redes de salud a nivel nacional.

## Ficha técnica

- **Capa original:** `msyd:RedesDeSalud`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_msyd.RedesDeSalud`](https://archive.org/details/geobolivia_msyd.RedesDeSalud)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_msyd.RedesDeSalud) (`https://archive.org/details/geobolivia_msyd.RedesDeSalud`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
