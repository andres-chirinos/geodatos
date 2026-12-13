---
type: "Dataset"
title: "Índice de Imágenes Satelitales SPOT de Bolivia"
description: "Mosaico de polígonos que indican las diferentes imágenes satelitales SPOT que cubren el territorio boliviano."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/metadata.json"
    title: "Metadatos de geonode:spot_b8a600cd en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Índice de Imágenes Satelitales SPOT de Bolivia"
    alt_label:
      - "geonode:spot_b8a600cd"
      - "geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40916
      sha256: "99a301a6cfc02b8472f3f839c206bb69347f4f379694700efeef5ef12157db65"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 245446
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98506
      sha256: "7508917423f86648c4390b6ddcc8215261999e803c7236abc3e962f769a3c7fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.039514, -22.979572, -57.044792, -9.63562]
---

# Índice de Imágenes Satelitales SPOT de Bolivia

Mosaico de polígonos que indican las diferentes imágenes satelitales SPOT que cubren el territorio boliviano.

## Ficha técnica

- **Capa original:** `geonode:spot_b8a600cd`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 445
- **Extensión WGS84:** `[-70.039514, -22.979572, -57.044792, -9.63562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_spot_b8a600cd`).
[^metadata]: Metadatos de geonode:spot_b8a600cd en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_spot_b8a600cd/datapackage.json`).
