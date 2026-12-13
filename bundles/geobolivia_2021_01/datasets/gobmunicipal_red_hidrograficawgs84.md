---
type: "Dataset"
title: "Mapa de la Red Hidrográfica del Municipio de La Paz"
description: "Identifica los ríos principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Río Beni, que nace en los nevados del Chacaltaya con el nombre de Choqueyapu; y en la medida que desci…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.red_hidrograficawgs84"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.red_hidrograficawgs84)"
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
      es: "Mapa de la Red Hidrográfica del Municipio de La Paz"
    alt_label:
      - "GobMunicipal:red_hidrograficawgs84"
      - "geobolivia_GobMunicipal.red_hidrograficawgs84"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.red_hidrograficawgs84/GobMunicipal:red_hidrograficawgs84.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 632396
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de la Red Hidrográfica del Municipio de La Paz

Identifica los ríos principales y afluentes que atraviesan el área urbana del Municipio de La Paz; toda esta red pertenece a la Cuenta Hidrográfica del Amazonas. La Principal arteria fluvial es el Río Beni, que nace en los nevados del Chacaltaya con el nombre de Choqueyapu; y en la medida que desciende se los conoce con el nombre de La Paz.

Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `GobMunicipal:red_hidrograficawgs84`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.red_hidrograficawgs84`](https://archive.org/details/geobolivia_GobMunicipal.red_hidrograficawgs84)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.red_hidrograficawgs84) (`https://archive.org/details/geobolivia_GobMunicipal.red_hidrograficawgs84`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
