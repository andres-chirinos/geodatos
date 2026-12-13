---
type: "Dataset"
title: "Pob porcinos"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/metadata.json"
    title: "Metadatos de geonode:pob_porcinos_c82a6a01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pob porcinos"
    alt_label:
      - "geonode:pob_porcinos_c82a6a01"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7210079
      sha256: "12ad90d6657b0e27cbb93cdf3f8c1d07ac2da1f7946ecc1026cf9bfc1215e50c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22449287
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1862316
      sha256: "b168bb3998112c98ed5f42798de4c01318869ebda9c5335ae95a8865953f70a7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.454849, -9.669644]
---

# Pob porcinos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_porcinos_c82a6a01`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 303
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.454849, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_porcinos_c82a6a01`).
[^metadata]: Metadatos de geonode:pob_porcinos_c82a6a01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_porcinos_c82a6a01/datapackage.json`).
