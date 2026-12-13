---
type: "Dataset"
title: "Balance hidrico 1980 2020"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/metadata.json"
    title: "Metadatos de geonode:balance_hidrico_1980_2020_7a8dffc8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Balance hidrico 1980 2020"
    alt_label:
      - "geonode:balance_hidrico_1980_2020_7a8dffc8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18532692
      sha256: "683c02099a477347a4611a505f55bb8e385d65accd588a4a420b3c89451def90"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58440571
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2343165
      sha256: "383495f1cbd9735c257d6f5b8b00586b4a7d5fb4ead72c8f67e1f8cf5a6ebf2f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Balance hidrico 1980 2020

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:balance_hidrico_1980_2020_7a8dffc8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_balance_hidrico_1980_2020_7a8dffc8`).
[^metadata]: Metadatos de geonode:balance_hidrico_1980_2020_7a8dffc8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_balance_hidrico_1980_2020_7a8dffc8/datapackage.json`).
