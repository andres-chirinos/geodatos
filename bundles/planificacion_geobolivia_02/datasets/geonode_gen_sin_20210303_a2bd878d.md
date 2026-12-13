---
type: "Dataset"
title: "Gen sin 20210303"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/metadata.json"
    title: "Metadatos de geonode:gen_sin_20210303_a2bd878d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Gen sin 20210303"
    alt_label:
      - "geonode:gen_sin_20210303_a2bd878d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6725
      sha256: "83ea821213024f77715920a49c7fa333ec61d42aeaa4813d4af5eabb1de9b5fb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16341
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25024
      sha256: "c5a936caa812dcc499c29a2936d02c815dbe6bf0c69928ab226dface9f64be62"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -63.139838, -13.747522]
---

# Gen sin 20210303

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20210303_a2bd878d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.181144, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gen_sin_20210303_a2bd878d`).
[^metadata]: Metadatos de geonode:gen_sin_20210303_a2bd878d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gen_sin_20210303_a2bd878d/datapackage.json`).
