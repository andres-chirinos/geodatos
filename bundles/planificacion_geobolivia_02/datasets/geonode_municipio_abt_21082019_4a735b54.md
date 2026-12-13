---
type: "Dataset"
title: "Municipio ABT 21/08/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/metadata.json"
    title: "Metadatos de geonode:municipio_abt_21082019_4a735b54 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipio ABT 21/08/2019"
    alt_label:
      - "geonode:municipio_abt_21082019_4a735b54"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 452676
      sha256: "3b03ee0a7ab6c70835b423e83fe908db3f4b6ae7bef67f86c5ef663203fa46c6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1043239
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99026
      sha256: "93a016df96f5ccc577b2e47e7c1794b06499858366c059d6ba1472342571052e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.481842, -20.442616, -57.636517, -13.475739]
---

# Municipio ABT 21/08/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipio_abt_21082019_4a735b54`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.481842, -20.442616, -57.636517, -13.475739]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipio_abt_21082019_4a735b54`).
[^metadata]: Metadatos de geonode:municipio_abt_21082019_4a735b54 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipio_abt_21082019_4a735b54/datapackage.json`).
