---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ríos Bolivia"
description: "Información geoespacial de los ríos que conforman la Cuenca Katari y Lago Menor del Titicaca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/metadata.json"
    title: "Metadatos de geonode:ckylmt_rios_cd86e5d0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ríos Bolivia"
    alt_label:
      - "geonode:ckylmt_rios_cd86e5d0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5216455
      sha256: "58fac950459aae4aecb121e87da674dbb511ac98a2f9def3bfa38110e6b24569"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13836602
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1279665
      sha256: "591b5da2ca0d903982618d49f55eafb8be801ded19685b884cc5fa96c4aa0a3d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.192606, -17.058088, -68.065863, -16.005727]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca - ríos Bolivia

Información geoespacial de los ríos que conforman la Cuenca Katari y Lago Menor del Titicaca, a escala 1:50.000, información actualizada en base a imágenes satelitales Bing Maps 2016, dato del Viceministerio de Recursos Hídricos y Riego a fecha noviembre 2017.

## Ficha técnica

- **Capa original:** `geonode:ckylmt_rios_cd86e5d0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8780
- **Extensión WGS84:** `[-69.192606, -17.058088, -68.065863, -16.005727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ckylmt_rios_cd86e5d0`).
[^metadata]: Metadatos de geonode:ckylmt_rios_cd86e5d0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ckylmt_rios_cd86e5d0/datapackage.json`).
