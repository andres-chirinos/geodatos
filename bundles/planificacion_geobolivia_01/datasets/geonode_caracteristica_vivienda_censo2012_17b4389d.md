---
type: "Dataset"
title: "Tenencia de la Vivienda según Municipio Censo 2012, Bolivia"
description: "Información geoespacial de las características de la tenencia de vivienda según Municipio como ser; total de vivienda, particular, colectiva, propia, alquilada, en contrato anticrético y alquiler, cedida por servicios, prestada por parientes o amigos y otra, elaborado en base a los datos del Censo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/metadata.json"
    title: "Metadatos de geonode:caracteristica_vivienda_censo2012_17b4389d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tenencia de la Vivienda según Municipio Censo 2012, Bolivia"
    alt_label:
      - "geonode:caracteristica_vivienda_censo2012_17b4389d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5983014
      sha256: "8b6203a6b0dce63a25799a513f638f12804fcf653f445f1b3d053f7a75f5a9f5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19851112
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1210065
      sha256: "75d0d6831a6310bcf39de3d1ac882f6a8102cd3f29e6a5b5f60cf2d1bbb2c274"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Tenencia de la Vivienda según Municipio Censo 2012, Bolivia

Información geoespacial de las características de la tenencia de vivienda según Municipio como ser; total de vivienda, particular, colectiva, propia, alquilada, en contrato anticrético y alquiler, cedida por servicios, prestada por parientes o amigos y otra, elaborado en base a los datos del Censo 2012 por GeoBolivia y con datos obtenidos del Instituto Nacional de Estadística. Cabe mencionar que los límites municipales solo son de carácter "referencial" y no tiene ningún valor jurídico legal.

## Ficha técnica

- **Capa original:** `geonode:caracteristica_vivienda_censo2012_17b4389d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_caracteristica_vivienda_censo2012_17b4389d`).
[^metadata]: Metadatos de geonode:caracteristica_vivienda_censo2012_17b4389d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_caracteristica_vivienda_censo2012_17b4389d/datapackage.json`).
