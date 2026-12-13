---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Lagunas, Bolivia"
description: "Información georreferenciada y la información relevante de las lagunas del Plan Director de la Cuenca del Río Rocha, en el departamento de Cochabamba, a escala 1:250.000. Información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/metadata.json"
    title: "Metadatos de geonode:crocha_lagunas_47ffa1f0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Lagunas, Bolivia"
    alt_label:
      - "geonode:crocha_lagunas_47ffa1f0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 79975
      sha256: "7a548ea6c31d4fee39042dd7f55b803a4e8192f688de2d095b34f20c408c7be2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 218591
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38962
      sha256: "7c3acf9bcda945a55bfe1f3b5e433c8247a5c20e0f0424586db164efddbe2d2a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.5156, -17.734903, -65.60478, -17.229915]
---

# Plan Director Cuenca Río Rocha - Lagunas, Bolivia

Información georreferenciada y la información relevante de las lagunas del Plan Director de la Cuenca del Río Rocha, en el departamento de Cochabamba, a escala 1:250.000. Información del Viceministerio de Recursos Hídricos y Riego, ha marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_lagunas_47ffa1f0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 100
- **Extensión WGS84:** `[-66.5156, -17.734903, -65.60478, -17.229915]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_lagunas_47ffa1f0`).
[^metadata]: Metadatos de geonode:crocha_lagunas_47ffa1f0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_lagunas_47ffa1f0/datapackage.json`).
