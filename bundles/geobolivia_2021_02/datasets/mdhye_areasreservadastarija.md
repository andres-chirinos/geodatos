---
type: "Dataset"
title: "Areas Reservadas en Tarija"
description: "Mapa de Areas reservadas en el departamento de Tarija"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/mdhye.AreasReservadasTarija"
    title: "Ítem archivado en Archive.org (mdhye.AreasReservadasTarija)"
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
      es: "Areas Reservadas en Tarija"
    alt_label:
      - "mdhye:AreasReservadasTarija"
      - "mdhye.AreasReservadasTarija"
  distributions:
    - ref: "https://archive.org/download/mdhye.AreasReservadasTarija/mdhye:AreasReservadasTarija.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6713
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Areas Reservadas en Tarija

Mapa de Areas reservadas en el departamento de Tarija

## Ficha técnica

- **Capa original:** `mdhye:AreasReservadasTarija`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`mdhye.AreasReservadasTarija`](https://archive.org/details/mdhye.AreasReservadasTarija)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (mdhye.AreasReservadasTarija) (`https://archive.org/details/mdhye.AreasReservadasTarija`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
