---
type: "Dataset"
title: "Areas Protegidas Departamentales 2012"
description: "Áreas protegidas departamentales, declaradas bajo protección de gobiernos departamentales por norma. (actualizada hasta 2012)"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/sernap.ap_departamentales_wgs84_2012"
    title: "Ítem archivado en Archive.org (sernap.ap_departamentales_wgs84_2012)"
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
      es: "Areas Protegidas Departamentales 2012"
    alt_label:
      - "sernap:ap_departamentales_wgs84_2012"
      - "sernap.ap_departamentales_wgs84_2012"
  distributions:
    - ref: "https://archive.org/download/sernap.ap_departamentales_wgs84_2012/sernap:ap_departamentales_wgs84_2012.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 386879
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Protegidas Departamentales 2012

Áreas protegidas departamentales, declaradas bajo protección de gobiernos departamentales por norma. (actualizada hasta 2012)

## Ficha técnica

- **Capa original:** `sernap:ap_departamentales_wgs84_2012`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`sernap.ap_departamentales_wgs84_2012`](https://archive.org/details/sernap.ap_departamentales_wgs84_2012)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (sernap.ap_departamentales_wgs84_2012) (`https://archive.org/details/sernap.ap_departamentales_wgs84_2012`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
