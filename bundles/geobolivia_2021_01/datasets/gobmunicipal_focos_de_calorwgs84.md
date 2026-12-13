---
type: "Dataset"
title: "Mapa de Identificación de Focos de Calor en el Municipio de La Paz"
description: "Muestra la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.focos_de_calorwgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.focos_de_calorwgs84)"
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
      es: "Mapa de Identificación de Focos de Calor en el Municipio de La Paz"
    alt_label:
      - "GobMunicipal:focos_de_calorwgs84"
      - "geobolivia_GobMunicipal.focos_de_calorwgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.focos_de_calorwgs84/GobMunicipal:focos_de_calorwgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121389
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Identificación de Focos de Calor en el Municipio de La Paz

Muestra la identificación y monitoreo a focos de calor, realizadas por medio de imágenes satelitales para la detección de altas temperaturas, los cuales necesariamente tienen que ser inspeccionados para determinar si son quemas o incendios forestales en el Municipio de La Paz.

## Ficha técnica

- **Capa original:** `GobMunicipal:focos_de_calorwgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.focos_de_calorwgs84`](https://archive.org/details/geobolivia_GobMunicipal.focos_de_calorwgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.focos_de_calorwgs84) (`https://archive.org/details/geobolivia_GobMunicipal.focos_de_calorwgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
