---
type: "Dataset"
title: "Mapa de Concesiones Mineras del Municipio de La Paz Mapa de Concesiones Mineras del Municipio de La Paz"
description: "Muestra información espacial de la localización e identificación de concesiones mineras en el Municipio de La Paz. Elaborado por el Gobierno Autónomo Municipal de La Paz, en el año 2013."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.concesiones_mineraswgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.concesiones_mineraswgs84)"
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
      es: "Mapa de Concesiones Mineras del Municipio de La Paz Mapa de Concesiones Mineras del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:concesiones_mineraswgs84"
      - "geobolivia_GobMunicipal.concesiones_mineraswgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.concesiones_mineraswgs84/GobMunicipal:concesiones_mineraswgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 125961
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Concesiones Mineras del Municipio de La Paz Mapa de Concesiones Mineras del Municipio de La Paz

Muestra información espacial de la localización e identificación de concesiones mineras en el Municipio de La Paz. Elaborado por el Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:concesiones_mineraswgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.concesiones_mineraswgs84`](https://archive.org/details/geobolivia_GobMunicipal.concesiones_mineraswgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.concesiones_mineraswgs84) (`https://archive.org/details/geobolivia_GobMunicipal.concesiones_mineraswgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
