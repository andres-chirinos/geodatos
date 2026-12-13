---
type: "Dataset"
title: "Puntos WIFI libre en el Municipio de Santa Cruz de la Sierra 2017"
description: "Hay muchos lugares en Santa Cruz de la Sierra con WiFi libre, gracias a este mapa elaborado por un colectivo podrás encontrar el más cercano a tu ubicación, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.wifi_libre_sc"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.wifi_libre_sc)"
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
      es: "Puntos WIFI libre en el Municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "GobMunicipal:wifi_libre_sc"
      - "geobolivia_GobMunicipal.wifi_libre_sc"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.wifi_libre_sc/GobMunicipal:wifi_libre_sc.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4601
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Puntos WIFI libre en el Municipio de Santa Cruz de la Sierra 2017

Hay muchos lugares en Santa Cruz de la Sierra con WiFi libre, gracias a este mapa elaborado por un colectivo podrás encontrar el más cercano a tu ubicación, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a 2017.

## Ficha técnica

- **Capa original:** `GobMunicipal:wifi_libre_sc`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.wifi_libre_sc`](https://archive.org/details/geobolivia_GobMunicipal.wifi_libre_sc)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.wifi_libre_sc) (`https://archive.org/details/geobolivia_GobMunicipal.wifi_libre_sc`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
