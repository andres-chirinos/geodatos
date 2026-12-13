---
type: "Dataset"
title: "Arroz"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/metadata.json"
    title: "Metadatos de geonode:arroz_59a9ab6d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Arroz"
    alt_label:
      - "geonode:arroz_59a9ab6d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2989249
      sha256: "f439d442ba617efaaf69c4e659d2efae23839d5da084331440b081b0c6719ca6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8962527
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 587494
      sha256: "d30fca869eec8319f9f2008a951966e1117ca54400fcd55adeb285ed02eb0159"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575003, -22.880069, -57.454643, -9.66952]
---

# Arroz

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:arroz_59a9ab6d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-69.575003, -22.880069, -57.454643, -9.66952]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_arroz_59a9ab6d`).
[^metadata]: Metadatos de geonode:arroz_59a9ab6d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_arroz_59a9ab6d/datapackage.json`).
