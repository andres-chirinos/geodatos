---
type: "Dataset"
title: "Comunidades con acceso a educación"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/metadata.json"
    title: "Metadatos de geonode:comunidades_con_acceso_a_educacion_12cab3a8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades con acceso a educación"
    alt_label:
      - "geonode:comunidades_con_acceso_a_educacion_12cab3a8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1081057
      sha256: "d659aa22e92064984ecc39d38de351291f0ecb2334b408af1055c987a16d4856"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6339910
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 440655
      sha256: "eeb2d2c159a9bd695de294dc0b399765f6d2a87df390a578902c55714a208350"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.636041, -22.8517, -57.505953, -9.699599]
---

# Comunidades con acceso a educación

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:comunidades_con_acceso_a_educacion_12cab3a8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18261
- **Extensión WGS84:** `[-69.636041, -22.8517, -57.505953, -9.699599]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_comunidades_con_acceso_a_educacion_12cab3a8`).
[^metadata]: Metadatos de geonode:comunidades_con_acceso_a_educacion_12cab3a8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_comunidades_con_acceso_a_educacion_12cab3a8/datapackage.json`).
