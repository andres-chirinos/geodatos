---
type: "Dataset"
title: "Plantilla para visualización de los departamentos de Bolivia, 2018"
description: "Capa vectorial fondos:departamentos_geo de GeoBolivia — Archivo histórico 2021 archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_fondos.departamentos_geo"
    title: "Ítem archivado en Archive.org (geobolivia_fondos.departamentos_geo)"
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
      es: "Plantilla para visualización de los departamentos de Bolivia, 2018"
    alt_label:
      - "fondos:departamentos_geo"
      - "geobolivia_fondos.departamentos_geo"
  distributions:
    - ref: "https://archive.org/download/geobolivia_fondos.departamentos_geo/fondos:departamentos_geo.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4565782
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Plantilla para visualización de los departamentos de Bolivia, 2018

Capa vectorial fondos:departamentos_geo de GeoBolivia — Archivo histórico 2021 archivada en Archive.org.

## Ficha técnica

- **Capa original:** `fondos:departamentos_geo`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_fondos.departamentos_geo`](https://archive.org/details/geobolivia_fondos.departamentos_geo)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_fondos.departamentos_geo) (`https://archive.org/details/geobolivia_fondos.departamentos_geo`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
