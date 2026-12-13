---
type: "Dataset"
title: "Focos avc 0206 1009"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/metadata.json"
    title: "Metadatos de geonode:focos_avc_0206_1009_84fc49ec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos avc 0206 1009"
    alt_label:
      - "geonode:focos_avc_0206_1009_84fc49ec"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20317
      sha256: "b2143066545c68b92fbc4322c588f0316b798ad564dae30af13696d34d8e3c85"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101675
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38698
      sha256: "891d04d109649b933b82cf851c607f7213771f7266cab924c55ca8df2561b536"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.42555, -21.98691, -58.26737, -10.58825]
---

# Focos avc 0206 1009

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_avc_0206_1009_84fc49ec`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 235
- **Extensión WGS84:** `[-69.42555, -21.98691, -58.26737, -10.58825]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_avc_0206_1009_84fc49ec`).
[^metadata]: Metadatos de geonode:focos_avc_0206_1009_84fc49ec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_avc_0206_1009_84fc49ec/datapackage.json`).
