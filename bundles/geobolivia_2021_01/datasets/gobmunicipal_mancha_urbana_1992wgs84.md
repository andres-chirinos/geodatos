---
type: "Dataset"
title: "Mapa de la mancha urbana del Municipio de La Paz, 1992"
description: "Muestra información de extensión espacial de la mancha urbana en el Municipio de La Paz en el año 1992. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.mancha_urbana_1992wgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.mancha_urbana_1992wgs84)"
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
      es: "Mapa de la mancha urbana del Municipio de La Paz, 1992"
    alt_label:
      - "GobMunicipal:mancha_urbana_1992wgs84"
      - "geobolivia_GobMunicipal.mancha_urbana_1992wgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.mancha_urbana_1992wgs84/GobMunicipal:mancha_urbana_1992wgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 433026
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de la mancha urbana del Municipio de La Paz, 1992

Muestra información de extensión espacial de la mancha urbana en el Municipio de La Paz en el año 1992.
Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:mancha_urbana_1992wgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.mancha_urbana_1992wgs84`](https://archive.org/details/geobolivia_GobMunicipal.mancha_urbana_1992wgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.mancha_urbana_1992wgs84) (`https://archive.org/details/geobolivia_GobMunicipal.mancha_urbana_1992wgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
