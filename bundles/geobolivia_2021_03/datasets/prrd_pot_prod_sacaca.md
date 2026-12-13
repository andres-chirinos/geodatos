---
type: "Dataset"
title: "Mapa de Potencialidades Productivas - Municipio de Sacaca"
description: "Cartografía de potencialidades productivas en el ámbito agropecuario - PROSUCO"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.Pot_Prod_Sacaca"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.Pot_Prod_Sacaca)"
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
      es: "Mapa de Potencialidades Productivas - Municipio de Sacaca"
    alt_label:
      - "prrd:Pot_Prod_Sacaca"
      - "geobolivia_prrd.Pot_Prod_Sacaca"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.Pot_Prod_Sacaca/prrd:Pot_Prod_Sacaca.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 536903
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Potencialidades Productivas - Municipio de Sacaca

Cartografía de potencialidades productivas en el ámbito agropecuario - PROSUCO

## Ficha técnica

- **Capa original:** `prrd:Pot_Prod_Sacaca`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.Pot_Prod_Sacaca`](https://archive.org/details/geobolivia_prrd.Pot_Prod_Sacaca)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.Pot_Prod_Sacaca) (`https://archive.org/details/geobolivia_prrd.Pot_Prod_Sacaca`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
