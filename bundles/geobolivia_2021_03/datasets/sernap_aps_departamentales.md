---
type: "Dataset"
title: "Areas Protegidas Departamentales 2002"
description: "Áreas protegidas departamentales, declaradas bajo protección de gobiernos departamentales por norma. (actualizada hasta 2002)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.APs_departamentales"
    title: "Ítem archivado en Archive.org (sernap.APs_departamentales)"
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
      es: "Areas Protegidas Departamentales 2002"
    alt_label:
      - "sernap:APs_departamentales"
      - "sernap.APs_departamentales"
  distributions:
    - ref: "https://archive.org/download/sernap.APs_departamentales/sernap:APs_departamentales.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 211805
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Departamentales 2002

Áreas protegidas departamentales, declaradas bajo protección de gobiernos departamentales por norma. (actualizada hasta 2002)

## Ficha técnica

- **Capa original:** `sernap:APs_departamentales`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.APs_departamentales`](https://archive.org/details/sernap.APs_departamentales)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.APs_departamentales) (`https://archive.org/details/sernap.APs_departamentales`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
