---
type: "Dataset"
title: "Sitios de colecta de aves en el departamento de Santa Cruz, Bolivia (2011)"
description: "Información geoespacial de la distribución sobre los lugares en los que se tomaron muestras de especies de aves (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/metadata.json"
    title: "Metadatos de geonode:colectaaves_2f6945d9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios de colecta de aves en el departamento de Santa Cruz, Bolivia (2011)"
    alt_label:
      - "geonode:colectaaves_2f6945d9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 316150
      sha256: "f5c2305a3866fc649351eb87e1508d535c5d2d8bfe9a511d952af2d0c9687ea8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11051209
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81834
      sha256: "e03ea907de3b35cc9781cc555f50df4bbe25988b5118459daffb12a1eed47790"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.71, -20.13167, -57.50639, -13.36833]
---

# Sitios de colecta de aves en el departamento de Santa Cruz, Bolivia (2011)

Información geoespacial de la distribución sobre los lugares en los que se tomaron muestras de especies de aves (nombre científico y nombre local). Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:colectaaves_2f6945d9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19676
- **Extensión WGS84:** `[-64.71, -20.13167, -57.50639, -13.36833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_colectaaves_2f6945d9`).
[^metadata]: Metadatos de geonode:colectaaves_2f6945d9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_colectaaves_2f6945d9/datapackage.json`).
