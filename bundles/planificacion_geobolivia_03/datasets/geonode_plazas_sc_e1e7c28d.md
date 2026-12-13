---
type: "Dataset"
title: "Localización de parques, plazas y áreas verdes del municipio Santa Cruz de la Sierra (2017)"
description: "Información geoespacial de la localización de los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para el público en general, información obtenida de la página web del Concejo Municipal de Santa Cruz de…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/metadata.json"
    title: "Metadatos de geonode:plazas_sc_e1e7c28d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de parques, plazas y áreas verdes del municipio Santa Cruz de la Sierra (2017)"
    alt_label:
      - "geonode:plazas_sc_e1e7c28d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4288
      sha256: "4cf0789b5a998a2ec2dfc0754481ada51132652e0e1fdaed352f0ce82eee91c9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9525
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19389
      sha256: "8f18f3fb0f7215449e5db41a7236c82590cb5dfccaf170febc80e45046faf0d4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.227142, -17.859285, -63.069935, -17.736036]
---

# Localización de parques, plazas y áreas verdes del municipio Santa Cruz de la Sierra (2017)

Información geoespacial de la localización de los parques, plazas y áreas verdes que se encuentra en la ciudad del Municipio de Santa Cruz de la Sierra, son lugares de recreación y esparcimiento para el público en general, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio del 2017.

## Ficha técnica

- **Capa original:** `geonode:plazas_sc_e1e7c28d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44
- **Extensión WGS84:** `[-63.227142, -17.859285, -63.069935, -17.736036]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_plazas_sc_e1e7c28d`).
[^metadata]: Metadatos de geonode:plazas_sc_e1e7c28d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_plazas_sc_e1e7c28d/datapackage.json`).
