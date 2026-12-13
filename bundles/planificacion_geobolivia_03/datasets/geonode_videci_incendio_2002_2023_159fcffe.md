---
type: "Dataset"
title: "RECURRENCIA HISTÓRICA DE INCENDIOS A NIVEL COMUNIDADES 2002-2023"
description: "El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia historica con datos del Observatorio Nacional de Desastres a nivel de Comunidades."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/metadata.json"
    title: "Metadatos de geonode:videci_incendio_2002_2023_159fcffe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "RECURRENCIA HISTÓRICA DE INCENDIOS A NIVEL COMUNIDADES 2002-2023"
    alt_label:
      - "geonode:videci_incendio_2002_2023_159fcffe"
      - "geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 282574
      sha256: "493a8164168f9a09672e1493e180857d78c50302ab6a2ed58f679e60e236bdb7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 978935
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 167516
      sha256: "f7fc604003a0ba95f909ecd75f90e6376a5e0ef99efe2fef00956deaabaff15a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.63722, -22.88463, -57.53139, -9.645199]
---

# RECURRENCIA HISTÓRICA DE INCENDIOS A NIVEL COMUNIDADES 2002-2023

El presente producto fue elaborado en la Infraestructura de datos espaciales del Sistema Integrado de Información y Alerta Para la Gestión del Riesgo de Desastres – SINAGERSAT. Esta cobertura muestra la recurrencia historica con datos del Observatorio Nacional de Desastres a nivel de Comunidades.

## Ficha técnica

- **Capa original:** `geonode:videci_incendio_2002_2023_159fcffe`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 391
- **Extensión WGS84:** `[-69.63722, -22.88463, -57.53139, -9.645199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_videci_incendio_2002_2023_159fcffe`).
[^metadata]: Metadatos de geonode:videci_incendio_2002_2023_159fcffe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_videci_incendio_2002_2023_159fcffe/datapackage.json`).
