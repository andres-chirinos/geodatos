---
type: "Dataset"
title: "Cuenca Río Mamoré - Microcuencas, Bolivia (2019)"
description: "Información geoespacial del límite de las 81 Microcuencas que conforman la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Info…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/metadata.json"
    title: "Metadatos de geonode:cuenca_mamore_microcuenca_25987e9e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Río Mamoré - Microcuencas, Bolivia (2019)"
    alt_label:
      - "geonode:cuenca_mamore_microcuenca_25987e9e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8651065
      sha256: "b63f6b2474038586fb9adf76a8e0382188eb89f07d75ebc71e12a80bd51f52de"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26970318
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1492767
      sha256: "ad46f149953045453cbbc4685b1b0fc1f7f48fb889a9b13163b104e96ba0e6f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.495142, -20.100009, -62.472788, -11.824656]
---

# Cuenca Río Mamoré - Microcuencas, Bolivia (2019)

Información geoespacial del límite de las 81 Microcuencas que conforman la Cuenca del Río Mamoré ubicada en los departamentos: Beni, Cochabamba, Santa Cruz, Potosí y Chuquisaca, con una superficie aproximada de 234.738,16 Km2, a escala 1:250.000. Esta Cuenca es parte de la Cuenca del Amazonas. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:cuenca_mamore_microcuenca_25987e9e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 81
- **Extensión WGS84:** `[-67.495142, -20.100009, -62.472788, -11.824656]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuenca_mamore_microcuenca_25987e9e`).
[^metadata]: Metadatos de geonode:cuenca_mamore_microcuenca_25987e9e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuenca_mamore_microcuenca_25987e9e/datapackage.json`).
