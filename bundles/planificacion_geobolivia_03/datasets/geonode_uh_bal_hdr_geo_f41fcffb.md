---
type: "Dataset"
title: "Balance Hídrico Promedio Anual de Bolivia (2016)"
description: "La presente cobertura de Balance Hídrico promedio anual muestra los valores de Precipitación, Evapotranspiración real y Escorrentía media anual por Unidad Hidrográfica, los valores obtenidos para cada una de las Unidades Hidrográficas de las tres grandes regiones hidrográficas están agrupados por n…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/metadata.json"
    title: "Metadatos de geonode:uh_bal_hdr_geo_f41fcffb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Balance Hídrico Promedio Anual de Bolivia (2016)"
    alt_label:
      - "geonode:uh_bal_hdr_geo_f41fcffb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 16214396
      sha256: "6679b1a67928771eb7346d8b4b8204da76799f1d11ebb23182ec1245bed4f347"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53456709
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2143950
      sha256: "f11c469e2b7b175797fa9401823744ffb385aa4ab83fe246cdf084efb225c1e0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Balance Hídrico Promedio Anual de Bolivia (2016)

La presente cobertura de Balance Hídrico promedio anual muestra los valores de Precipitación, Evapotranspiración real y Escorrentía media anual por Unidad Hidrográfica, los valores obtenidos para cada una de las Unidades Hidrográficas de las tres grandes regiones hidrográficas están agrupados por niveles de clasificación según la metodología Pfafstetter. Comprende los periodos 1998/99 y 2010/11.

## Ficha técnica

- **Capa original:** `geonode:uh_bal_hdr_geo_f41fcffb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_uh_bal_hdr_geo_f41fcffb`).
[^metadata]: Metadatos de geonode:uh_bal_hdr_geo_f41fcffb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_uh_bal_hdr_geo_f41fcffb/datapackage.json`).
