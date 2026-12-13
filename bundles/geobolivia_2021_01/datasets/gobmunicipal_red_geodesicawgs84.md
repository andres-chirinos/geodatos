---
type: "Dataset"
title: "Mapa de Red Geodésica del Municipio de La Paz"
description: "Muestra la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. Elaborado por el Gobierno Autónomo Municipal de La Paz,…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.red_geodesicawgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.red_geodesicawgs84)"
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
      es: "Mapa de Red Geodésica del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:red_geodesicawgs84"
      - "geobolivia_GobMunicipal.red_geodesicawgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.red_geodesicawgs84/GobMunicipal:red_geodesicawgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 273832
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Red Geodésica del Municipio de La Paz

Muestra la distribución y localización de la red geodésica, que es un conjunto de puntos ubicados en la superficie terrestre, en los cuales se determinan su posición geográfica (latitud, longitud y elevación) mediante el uso de receptores GPS. Elaborado por el Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:red_geodesicawgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.red_geodesicawgs84`](https://archive.org/details/geobolivia_GobMunicipal.red_geodesicawgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.red_geodesicawgs84) (`https://archive.org/details/geobolivia_GobMunicipal.red_geodesicawgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
