---
type: "Dataset"
title: "Localización de aeropuertos del Estado Plurinacional de Bolivia 2016"
description: "Instalación que ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, actualizado por Administracion de Aeropuertos y Servicios Auxiliares a la Navegación Aérea, 2016."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_igm.AEROPUERTOS"
    title: "Ítem archivado en Archive.org (geobolivia_igm.AEROPUERTOS)"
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
      es: "Localización de aeropuertos del Estado Plurinacional de Bolivia 2016"
    alt_label:
      - "igm:AEROPUERTOS"
      - "geobolivia_igm.AEROPUERTOS"
  distributions:
    - ref: "https://archive.org/download/geobolivia_igm.AEROPUERTOS/igm:AEROPUERTOS.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16570
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de aeropuertos del Estado Plurinacional de Bolivia 2016

Instalación que ocupa una superficie extensa de terreno con pistas adecuadas para el aterrizaje y despegue de aeronaves, actualizado por Administracion de Aeropuertos y Servicios Auxiliares a la Navegación Aérea, 2016.

## Ficha técnica

- **Capa original:** `igm:AEROPUERTOS`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_igm.AEROPUERTOS`](https://archive.org/details/geobolivia_igm.AEROPUERTOS)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_igm.AEROPUERTOS) (`https://archive.org/details/geobolivia_igm.AEROPUERTOS`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
