---
type: "Dataset"
title: "Establecimientos de SENASAG"
description: "Puestos de control del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) Distrital La Paz 2012."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/senasag.senasag"
    title: "Ítem archivado en Archive.org (senasag.senasag)"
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
      es: "Establecimientos de SENASAG"
    alt_label:
      - "senasag:senasag"
      - "senasag.senasag"
  distributions:
    - ref: "https://archive.org/download/senasag.senasag/senasag:senasag.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3186
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Establecimientos de SENASAG

Puestos de control del Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria (SENASAG) Distrital La Paz 2012.

## Ficha técnica

- **Capa original:** `senasag:senasag`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`senasag.senasag`](https://archive.org/details/senasag.senasag)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (senasag.senasag) (`https://archive.org/details/senasag.senasag`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
