---
type: "Dataset"
title: "Límite Municipal de Sacaba Departamento de Cochabamba"
description: "Muestra el límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.limite_municipal_sacaba_cba"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.limite_municipal_sacaba_cba)"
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
      es: "Límite Municipal de Sacaba Departamento de Cochabamba"
    alt_label:
      - "GobMunicipal:limite_municipal_sacaba_cba"
      - "geobolivia_GobMunicipal.limite_municipal_sacaba_cba"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.limite_municipal_sacaba_cba/GobMunicipal:limite_municipal_sacaba_cba.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32310
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Límite Municipal de Sacaba Departamento de Cochabamba

Muestra el límite referencial del Gobierno Autónomo Municipal de Sacaba del departamento de Cochabamba.

## Ficha técnica

- **Capa original:** `GobMunicipal:limite_municipal_sacaba_cba`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.limite_municipal_sacaba_cba`](https://archive.org/details/geobolivia_GobMunicipal.limite_municipal_sacaba_cba)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.limite_municipal_sacaba_cba) (`https://archive.org/details/geobolivia_GobMunicipal.limite_municipal_sacaba_cba`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
