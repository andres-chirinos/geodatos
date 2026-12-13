---
type: "Dataset"
title: "Mapa de Actividad Económica en el Municipio de La Paz"
description: "Muestra información de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio en vía pú…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.actividad_economicawgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.actividad_economicawgs84)"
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
      es: "Mapa de Actividad Económica en el Municipio de La Paz"
    alt_label:
      - "GobMunicipal:actividad_economicawgs84"
      - "geobolivia_GobMunicipal.actividad_economicawgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.actividad_economicawgs84/GobMunicipal:actividad_economicawgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 45400
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Actividad Económica en el Municipio de La Paz

Muestra información de la actividad económica a partir de un eje central y sus ramificaciones, que son elementos ordenadores del tejido urbano. En la ciudad existe una red comercial de importancia urbana conformada por mercados, ferias establecidas y de funcionamiento permanente, comercio en vía pública, tambos y comercio en edificios en el Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:actividad_economicawgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.actividad_economicawgs84`](https://archive.org/details/geobolivia_GobMunicipal.actividad_economicawgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.actividad_economicawgs84) (`https://archive.org/details/geobolivia_GobMunicipal.actividad_economicawgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
