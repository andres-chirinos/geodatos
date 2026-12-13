---
type: "Dataset"
title: "Estado de conservación de la vegetación en el Departamento de Santa Cruz (2011)"
description: "Información geoespacial del estado de conservación de la vegetación en el departamento de Santa Cruz, donde se puede observar toda una gama de diferentes estados de conservación de la estructura y composición de la cobertura vegetal, incluyendo grandes áreas de bosques degradados y empobrecidos tan…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/metadata.json"
    title: "Metadatos de geonode:estado_conservacion_vegetacion_87b060f5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Estado de conservación de la vegetación en el Departamento de Santa Cruz (2011)"
    alt_label:
      - "geonode:estado_conservacion_vegetacion_87b060f5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12965607
      sha256: "6c951abc6e29a3ab90dd2fdc19fc2491f51b1e713a37d3e09b26aff5aaf888e9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47379097
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 10707835
      sha256: "70f97c439e85c8a3bdb5b3f51fa1f7e6b8e0807a6bcb8e73fefdb60dd84c2559"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.838272, -20.469907, -57.453496, -13.4728]
---

# Estado de conservación de la vegetación en el Departamento de Santa Cruz (2011)

Información geoespacial del estado de conservación de la vegetación en el departamento de Santa Cruz, donde se puede observar toda una gama de diferentes estados de conservación de la estructura y composición de la cobertura vegetal, incluyendo grandes áreas de bosques degradados y empobrecidos tanto en sus recursos forestales como en su biodiversidad, estas alteraciones responden al impacto de perturbaciones antrópicas especificas, tales como extracción de madera y leña, propagación de quemas o incendios, ganadería extensiva, talas, caminos,etc . Elaborado por el Plan de Ordenamiento Territorial en el Departamento de Santa Cruz en el año 2011 a escala 1:100000.

## Ficha técnica

- **Capa original:** `geonode:estado_conservacion_vegetacion_87b060f5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14514
- **Extensión WGS84:** `[-64.838272, -20.469907, -57.453496, -13.4728]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_estado_conservacion_vegetacion_87b060f5`).
[^metadata]: Metadatos de geonode:estado_conservacion_vegetacion_87b060f5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_estado_conservacion_vegetacion_87b060f5/datapackage.json`).
