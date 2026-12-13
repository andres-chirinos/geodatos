---
type: "Dataset"
title: "Agua detectada a través de satélite en el Departamento de Cochabamba 2018"
description: "Identifica el agua estancada detectada por satélite sobre el departamento de Cochabamba en Bolivia, a partir del 10 de febrero de 2018, luego de las fuertes lluvias que causaron graves inundaciones en la zona. El análisis se realizó utilizando imágenes de Sentinel -1b y Radarsat-2 a los días 9, 10…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/onu.ST20180210_FloodExtent_Cochabamba"
    title: "Ítem archivado en Archive.org (onu.ST20180210_FloodExtent_Cochabamba)"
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
      es: "Agua detectada a través de satélite en el Departamento de Cochabamba 2018"
    alt_label:
      - "onu:ST20180210_FloodExtent_Cochabamba"
      - "onu.ST20180210_FloodExtent_Cochabamba"
  distributions:
    - ref: "https://archive.org/download/onu.ST20180210_FloodExtent_Cochabamba/onu:ST20180210_FloodExtent_Cochabamba.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4184652
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Agua detectada a través de satélite en el Departamento de Cochabamba 2018

Identifica el agua estancada detectada por satélite sobre el departamento de Cochabamba en Bolivia, a partir del 10 de febrero de 2018, luego de las fuertes lluvias que causaron graves inundaciones en la zona. El análisis se realizó utilizando imágenes de Sentinel -1b y Radarsat-2 a los días 9, 10 y 12 de febrero de 2018, respectivamente.

## Ficha técnica

- **Capa original:** `onu:ST20180210_FloodExtent_Cochabamba`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`onu.ST20180210_FloodExtent_Cochabamba`](https://archive.org/details/onu.ST20180210_FloodExtent_Cochabamba)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (onu.ST20180210_FloodExtent_Cochabamba) (`https://archive.org/details/onu.ST20180210_FloodExtent_Cochabamba`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
