---
type: "Dataset"
title: "Áreas Reservadas YPFB, Bolivia"
description: "Localización de Áreas Reservadas a favor de YPFB Corporación (99) con potencial hidrocarburífero para exploración de acuerdo al Decreto Supremo 2549. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_ypfb.areas_reservadas"
    title: "Ítem archivado en Archive.org (geobolivia_ypfb.areas_reservadas)"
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
      es: "Áreas Reservadas YPFB, Bolivia"
    alt_label:
      - "ypfb:areas_reservadas"
      - "geobolivia_ypfb.areas_reservadas"
  distributions:
    - ref: "https://archive.org/download/geobolivia_ypfb.areas_reservadas/ypfb:areas_reservadas.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 115347
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Áreas Reservadas YPFB, Bolivia

Localización de Áreas Reservadas a favor de YPFB Corporación (99) con potencial hidrocarburífero para exploración de acuerdo al Decreto Supremo 2549. Esta información proviene de la Infraestructura de Datos Espaciales de Hidrocarburos de Yacimientos Petrolíferos Fiscales Bolivianos - YPFB.

## Ficha técnica

- **Capa original:** `ypfb:areas_reservadas`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_ypfb.areas_reservadas`](https://archive.org/details/geobolivia_ypfb.areas_reservadas)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_ypfb.areas_reservadas) (`https://archive.org/details/geobolivia_ypfb.areas_reservadas`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
