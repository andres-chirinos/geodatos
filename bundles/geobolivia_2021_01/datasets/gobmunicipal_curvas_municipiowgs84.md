---
type: "Dataset"
title: "Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz"
description: "Representación cartográfica de las curvas de nivel cada 200 metros del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.curvas_municipiowgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.curvas_municipiowgs84)"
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
      es: "Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:curvas_municipiowgs84"
      - "geobolivia_GobMunicipal.curvas_municipiowgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.curvas_municipiowgs84/GobMunicipal:curvas_municipiowgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7081941
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Curvas de Nivel (200 metros) del Municipio de La Paz

Representación cartográfica de las curvas de nivel cada 200 metros del municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:curvas_municipiowgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.curvas_municipiowgs84`](https://archive.org/details/geobolivia_GobMunicipal.curvas_municipiowgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.curvas_municipiowgs84) (`https://archive.org/details/geobolivia_GobMunicipal.curvas_municipiowgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
