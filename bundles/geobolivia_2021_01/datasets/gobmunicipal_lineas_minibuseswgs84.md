---
type: "Dataset"
title: "Mapa de las lineas de transporte de minibuses del Municipio de La Paz, 2013"
description: "Muestra información de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.lineas_minibuseswgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.lineas_minibuseswgs84)"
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
      es: "Mapa de las lineas de transporte de minibuses del Municipio de La Paz, 2013"
    alt_label:
      - "GobMunicipal:lineas_minibuseswgs84"
      - "geobolivia_GobMunicipal.lineas_minibuseswgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.lineas_minibuseswgs84/GobMunicipal:lineas_minibuseswgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4257789
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de las lineas de transporte de minibuses del Municipio de La Paz, 2013

Muestra información de la distribución de las líneas de transporte de minibuses que dan servicio a los ciudadanos, característica fundamental en el sistema de transporte del Municipio de La Paz. Elaborado por Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:lineas_minibuseswgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.lineas_minibuseswgs84`](https://archive.org/details/geobolivia_GobMunicipal.lineas_minibuseswgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.lineas_minibuseswgs84) (`https://archive.org/details/geobolivia_GobMunicipal.lineas_minibuseswgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
