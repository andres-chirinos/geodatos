---
type: "Dataset"
title: "Puntos de conectividad y accesibilidad a internet, Bolivia 2017"
description: "Localización de puntos de conectividad y accesibilidad a internet, en el territorio nacional, dato actualizado a noviembre del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_AGETIC.DNS_CONTROL_INTERNET"
    title: "Ítem archivado en Archive.org (geobolivia_AGETIC.DNS_CONTROL_INTERNET)"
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
      es: "Puntos de conectividad y accesibilidad a internet, Bolivia 2017"
    alt_label:
      - "AGETIC:DNS_CONTROL_INTERNET"
      - "geobolivia_AGETIC.DNS_CONTROL_INTERNET"
  distributions:
    - ref: "https://archive.org/download/geobolivia_AGETIC.DNS_CONTROL_INTERNET/AGETIC:DNS_CONTROL_INTERNET.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3665
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos de conectividad y accesibilidad a internet, Bolivia 2017

Localización de puntos de conectividad y accesibilidad a internet, en el territorio nacional, dato actualizado a noviembre del 2017.

## Ficha técnica

- **Capa original:** `AGETIC:DNS_CONTROL_INTERNET`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_AGETIC.DNS_CONTROL_INTERNET`](https://archive.org/details/geobolivia_AGETIC.DNS_CONTROL_INTERNET)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_AGETIC.DNS_CONTROL_INTERNET) (`https://archive.org/details/geobolivia_AGETIC.DNS_CONTROL_INTERNET`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
