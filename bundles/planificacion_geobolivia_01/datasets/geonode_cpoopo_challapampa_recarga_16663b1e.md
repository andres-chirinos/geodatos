---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1, Bolivia"
description: "Información geoespacial del sector de la recarga 1, en la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/metadata.json"
    title: "Metadatos de geonode:cpoopo_challapampa_recarga_16663b1e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1, Bolivia"
    alt_label:
      - "geonode:cpoopo_challapampa_recarga_16663b1e"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34014
      sha256: "a53e34cb74254b458562556090056228c4a3f89a8f4cff1a5790053c3931a39f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 171944
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33701
      sha256: "5309ccf3c4d7c16a6a77eb6fce867d0a3f3ff88fcb01f72b9805e584b993b9f5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.07977, -17.838087, -66.900258, -17.53452]
---

# Plan Director Cuenca Lago Poopó - Challapampa Sector de Recarga 1, Bolivia

Información geoespacial del sector de la recarga 1, en la Cuenca del Lago Poopó, dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_challapampa_recarga_16663b1e`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.07977, -17.838087, -66.900258, -17.53452]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_challapampa_recarga_16663b1e`).
[^metadata]: Metadatos de geonode:cpoopo_challapampa_recarga_16663b1e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_challapampa_recarga_16663b1e/datapackage.json`).
