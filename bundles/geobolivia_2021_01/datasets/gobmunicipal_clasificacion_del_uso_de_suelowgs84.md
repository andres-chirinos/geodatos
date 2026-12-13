---
type: "Dataset"
title: "Mapa de Clasificación del Uso del Suelo del Municipio de La Paz"
description: "Muestra información espacial de la clasificación del uso de suelo en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84)"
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
      es: "Mapa de Clasificación del Uso del Suelo del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:clasificacion_del_uso_de_suelowgs84"
      - "geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84/GobMunicipal:clasificacion_del_uso_de_suelowgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4436842
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Clasificación del Uso del Suelo del Municipio de La Paz

Muestra información espacial de la clasificación del uso de suelo en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:clasificacion_del_uso_de_suelowgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84`](https://archive.org/details/geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84) (`https://archive.org/details/geobolivia_GobMunicipal.clasificacion_del_uso_de_suelowgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
