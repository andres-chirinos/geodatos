---
type: "Dataset"
title: "Mapa de Puertos Suramerica, 2015"
description: "Puntos que representan la ubicación geográfica de puertos marítimos y fluviales. Incluye información acerca de: nombre, Uso/función, necesidad de dragado, condición operacional, propiedad de la infraestructura entre otras."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_cosiplan.puerto"
    title: "Ítem archivado en Archive.org (geobolivia_cosiplan.puerto)"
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
      es: "Mapa de Puertos Suramerica, 2015"
    alt_label:
      - "cosiplan:puerto"
      - "geobolivia_cosiplan.puerto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_cosiplan.puerto/cosiplan:puerto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 416673
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Puertos Suramerica, 2015

Puntos que representan la ubicación geográfica de puertos marítimos y fluviales. Incluye información acerca de: nombre, Uso/función, necesidad de dragado, condición operacional, propiedad de la infraestructura entre otras.

## Ficha técnica

- **Capa original:** `cosiplan:puerto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_cosiplan.puerto`](https://archive.org/details/geobolivia_cosiplan.puerto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_cosiplan.puerto) (`https://archive.org/details/geobolivia_cosiplan.puerto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
