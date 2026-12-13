---
type: "Dataset"
title: "Cantidad de Familias afectadas por lluvia el año (2022)"
description: "Representa la cantidad de viviendas afectadas por lluvias el año 2022, esta información fue generada por el Viceministerio de Defensa Civil."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/metadata.json"
    title: "Metadatos de geonode:afectacion_lluvia_2022_6b46889d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cantidad de Familias afectadas por lluvia el año (2022)"
    alt_label:
      - "geonode:afectacion_lluvia_2022_6b46889d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8255763
      sha256: "d542b904b30ec2e5ee22abde6cb44bd175183171b40c05a7a7406119d2840443"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27800074
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1993545
      sha256: "a2fd18245609a42ab74a3ff34278522e049c97dba131e3dfddd8052f4ba142a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cantidad de Familias afectadas por lluvia el año (2022)

Representa la cantidad de viviendas afectadas por lluvias el año 2022, esta información fue generada por el Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `geonode:afectacion_lluvia_2022_6b46889d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_afectacion_lluvia_2022_6b46889d`).
[^metadata]: Metadatos de geonode:afectacion_lluvia_2022_6b46889d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_afectacion_lluvia_2022_6b46889d/datapackage.json`).
