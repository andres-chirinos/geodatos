---
type: "Dataset"
title: "Layer 20 manejo vicuñas"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/metadata.json"
    title: "Metadatos de geonode:layer_20_manejo_vicunas_a71cf26f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 20 manejo vicuñas"
    alt_label:
      - "geonode:layer_20_manejo_vicunas_a71cf26f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28521
      sha256: "a788ec12afcc469487f65e21b76802dbc2ae22c9d62c675b914ebe4974c9e836"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 76812
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24212
      sha256: "5f23469f5936d9c17bb5283a6c74f865c09fb9116450386ffdf962c8909425de"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.364577, -22.906219, -64.950029, -14.732621]
---

# Layer 20 manejo vicuñas

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_20_manejo_vicunas_a71cf26f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.364577, -22.906219, -64.950029, -14.732621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_20_manejo_vicunas_a71cf26f`).
[^metadata]: Metadatos de geonode:layer_20_manejo_vicunas_a71cf26f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_20_manejo_vicunas_a71cf26f/datapackage.json`).
