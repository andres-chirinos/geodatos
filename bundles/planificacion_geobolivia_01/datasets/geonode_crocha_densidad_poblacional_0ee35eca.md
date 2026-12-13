---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia"
description: "Información geoespacial de la población por microcuencas de la Cuenca del Río Rocha del Departamento de Cochabamba, con datos del Instituto Nacional de Estadística (INE) censo 2012, con categorías: Muy Baja, Baja, Media, Alta y Muy Alta, información del Viceministerio de Recursos Hídricos y Riego,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/metadata.json"
    title: "Metadatos de geonode:crocha_densidad_poblacional_0ee35eca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia"
    alt_label:
      - "geonode:crocha_densidad_poblacional_0ee35eca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 519884
      sha256: "fc793fc244825ea87e2e617e34e0902599b85288e6b801cb723ba6243e955f2e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1527602
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 161855
      sha256: "2fdfd6094383d90fbd890355dcb37cdb1015d8adb3abff41e9f34d3d2788d167"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.536191, -17.870027, -65.574648, -17.231247]
---

# Plan Director Cuenca Río Rocha - Población por Microcuencas, Bolivia

Información geoespacial de la población por microcuencas de la Cuenca del Río Rocha del Departamento de Cochabamba, con datos del Instituto Nacional de Estadística (INE) censo 2012, con categorías: Muy Baja, Baja, Media, Alta y Muy Alta, información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_densidad_poblacional_0ee35eca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 68
- **Extensión WGS84:** `[-66.536191, -17.870027, -65.574648, -17.231247]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_densidad_poblacional_0ee35eca`).
[^metadata]: Metadatos de geonode:crocha_densidad_poblacional_0ee35eca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_densidad_poblacional_0ee35eca/datapackage.json`).
