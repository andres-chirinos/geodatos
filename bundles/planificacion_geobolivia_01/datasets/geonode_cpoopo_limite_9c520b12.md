---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Límite, Bolivia (2018)"
description: "Información geoespacial del límite del área de intervención de la Cuenca del Lago Poopó, que es parte del Plan Director, tiene un área aproximada de 25.224 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/metadata.json"
    title: "Metadatos de geonode:cpoopo_limite_9c520b12 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Límite, Bolivia (2018)"
    alt_label:
      - "geonode:cpoopo_limite_9c520b12"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 563038
      sha256: "2909d21aa078a4e22f2abd4e40b0082f46040f297c1bacc7b166e02e15c53aff"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1109374
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57717
      sha256: "b687b7de584c9a4f720041206968c646e7004a0cd88edbda643016336be64034"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.095106, -20.014114, -66.343237, -17.134542]
---

# Plan Director Cuenca Lago Poopó - Límite, Bolivia (2018)

Información geoespacial del límite del área de intervención de la Cuenca del Lago Poopó, que es parte del Plan Director, tiene un área aproximada de 25.224 Km2. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_limite_9c520b12`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.095106, -20.014114, -66.343237, -17.134542]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_limite_9c520b12`).
[^metadata]: Metadatos de geonode:cpoopo_limite_9c520b12 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_limite_9c520b12/datapackage.json`).
