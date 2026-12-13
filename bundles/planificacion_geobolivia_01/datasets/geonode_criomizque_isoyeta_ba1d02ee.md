---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Isoyetas, Bolivia"
description: "Información geoespacial de la distribución espacial de isoyetas, que representan la misma precipitación en la Cuenca del Río Mizque los rangos van de 28 a 71 mm, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/metadata.json"
    title: "Metadatos de geonode:criomizque_isoyeta_ba1d02ee en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Isoyetas, Bolivia"
    alt_label:
      - "geonode:criomizque_isoyeta_ba1d02ee"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10347814
      sha256: "51b21a57ad895db8a41a01c022dc7868fd88e56e850577e17afb9e9be9f1bdd3"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25029809
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 913196
      sha256: "35e820a421807452b137692d45f1c6013fe4d90e33e596f6a074b6e19581f754"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787854, -18.715702, -64.112993, -17.49917]
---

# Plan Director Cuenca Río Mizque - Isoyetas, Bolivia

Información geoespacial de la distribución espacial de isoyetas, que representan la misma precipitación en la Cuenca del Río Mizque los rangos van de 28 a 71 mm, información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_isoyeta_ba1d02ee`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 52
- **Extensión WGS84:** `[-65.787854, -18.715702, -64.112993, -17.49917]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_isoyeta_ba1d02ee`).
[^metadata]: Metadatos de geonode:criomizque_isoyeta_ba1d02ee en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_isoyeta_ba1d02ee/datapackage.json`).
