---
type: "Dataset"
title: "Mapa de Áreas Verdes (buffer) del Municipio de La Paz"
description: "Presenta información de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz. Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.areas_verdes_bufferinwgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.areas_verdes_bufferinwgs84)"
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
      es: "Mapa de Áreas Verdes (buffer) del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:areas_verdes_bufferinwgs84"
      - "geobolivia_GobMunicipal.areas_verdes_bufferinwgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.areas_verdes_bufferinwgs84/GobMunicipal:areas_verdes_bufferinwgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2905843
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Áreas Verdes (buffer) del Municipio de La Paz

Presenta información de la identificación de buffers (áreas de influencia) de áreas verdes de 20, 40 y 80 metros de distancia, localizados en la Ciudad de La Paz. Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:areas_verdes_bufferinwgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.areas_verdes_bufferinwgs84`](https://archive.org/details/geobolivia_GobMunicipal.areas_verdes_bufferinwgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.areas_verdes_bufferinwgs84) (`https://archive.org/details/geobolivia_GobMunicipal.areas_verdes_bufferinwgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
