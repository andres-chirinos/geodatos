---
type: "Dataset"
title: "Pob camelidos"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/metadata.json"
    title: "Metadatos de geonode:pob_camelidos_bf27b687 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pob camelidos"
    alt_label:
      - "geonode:pob_camelidos_bf27b687"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3683594
      sha256: "688c8f5c8a83db1f0941e7e4cfbb1d61d7d0ea74d8ac8aeac755ace82b99ad46"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10397903
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 556695
      sha256: "3839a9f46207afaba24c7317b03c0e38381a714dffe0b175a9b409d6185acd56"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.636926, -13.759624]
---

# Pob camelidos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_camelidos_bf27b687`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 150
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.636926, -13.759624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_camelidos_bf27b687`).
[^metadata]: Metadatos de geonode:pob_camelidos_bf27b687 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_camelidos_bf27b687/datapackage.json`).
