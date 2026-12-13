---
type: "Dataset"
title: "Pozos de agua Subterránea - Tilata"
description: "Localización de pozos de agua subterránea."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ird.POZOS_T"
    title: "Ítem archivado en Archive.org (geobolivia_ird.POZOS_T)"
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
      es: "Pozos de agua Subterránea - Tilata"
    alt_label:
      - "ird:POZOS_T"
      - "geobolivia_ird.POZOS_T"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ird.POZOS_T/ird:POZOS_T.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9860
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Pozos de agua Subterránea - Tilata

Localización de pozos de agua subterránea.

## Ficha técnica

- **Capa original:** `ird:POZOS_T`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ird.POZOS_T`](https://archive.org/details/geobolivia_ird.POZOS_T)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ird.POZOS_T) (`https://archive.org/details/geobolivia_ird.POZOS_T`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
