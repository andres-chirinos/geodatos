---
type: "Dataset"
title: "Proyectos de Inversión de Riego Bolivia 2017"
description: "Este mapa muestra lo localización de los proyectos de inversión de riego en el territorio nacional. Actualizados a febrero del 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_mdmaya.proyectos_inv_riego_feb2017"
    title: "Ítem archivado en Archive.org (geobolivia_mdmaya.proyectos_inv_riego_feb2017)"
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
      es: "Proyectos de Inversión de Riego Bolivia 2017"
    alt_label:
      - "mdmaya:proyectos_inv_riego_feb2017"
      - "geobolivia_mdmaya.proyectos_inv_riego_feb2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_mdmaya.proyectos_inv_riego_feb2017/mdmaya:proyectos_inv_riego_feb2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267464
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Proyectos de Inversión de Riego Bolivia 2017

Este mapa muestra lo localización de los proyectos de inversión de riego en el territorio nacional. Actualizados a febrero del 2017.

## Ficha técnica

- **Capa original:** `mdmaya:proyectos_inv_riego_feb2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_mdmaya.proyectos_inv_riego_feb2017`](https://archive.org/details/geobolivia_mdmaya.proyectos_inv_riego_feb2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_mdmaya.proyectos_inv_riego_feb2017) (`https://archive.org/details/geobolivia_mdmaya.proyectos_inv_riego_feb2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
