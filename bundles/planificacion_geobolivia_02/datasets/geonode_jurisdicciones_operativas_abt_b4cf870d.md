---
type: "Dataset"
title: "Jurisdicciones Operativas de la ABT Bolivia"
description: "Información geoespacial de las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/metadata.json"
    title: "Metadatos de geonode:jurisdicciones_operativas_abt_b4cf870d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Jurisdicciones Operativas de la ABT Bolivia"
    alt_label:
      - "geonode:jurisdicciones_operativas_abt_b4cf870d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2419670
      sha256: "069fa729ebc1de2a69ac1e0bcacd49c0d92cb03a81e6e22c13cac4e9e7ff85aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7664201
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 515659
      sha256: "54b2c1bcb2c368668ec9aecc88764ce5f2a14d812c0c07ad0f716594793f3215"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Jurisdicciones Operativas de la ABT Bolivia

Información geoespacial de las jurisdicciones operativas de la Autoridad de Fiscalización y Control Social de Bosques y Tierra (ABT), que se encuentran en el territorio nacional, información proporcionada de la ABT.

## Ficha técnica

- **Capa original:** `geonode:jurisdicciones_operativas_abt_b4cf870d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 33
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_jurisdicciones_operativas_abt_b4cf870d`).
[^metadata]: Metadatos de geonode:jurisdicciones_operativas_abt_b4cf870d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_jurisdicciones_operativas_abt_b4cf870d/datapackage.json`).
