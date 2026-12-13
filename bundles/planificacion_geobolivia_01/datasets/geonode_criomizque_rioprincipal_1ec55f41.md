---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - ríos Principales, Bolivia"
description: "Información geoespacial de la ubicación de los ríos principales que conforman la Cuenca Río Mizque aproximadamente son 20. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha septiembre del 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/metadata.json"
    title: "Metadatos de geonode:criomizque_rioprincipal_1ec55f41 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - ríos Principales, Bolivia"
    alt_label:
      - "geonode:criomizque_rioprincipal_1ec55f41"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 52118
      sha256: "4c6e72b1987b98cacac7afa096b6eb51b0eb8b049d2a15c6966258989be63da1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 126622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38724
      sha256: "b1a495707728775dd0272bef644ba89e5f1a0e67260e2360a0b894c21f790674"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.661654, -18.666084, -64.28021, -17.572674]
---

# Plan Director Cuenca Río Mizque - ríos Principales, Bolivia

Información geoespacial de la ubicación de los ríos principales que conforman la Cuenca Río Mizque aproximadamente son 20. Información obtenida del Viceministerio de Recursos Hídricos y Riego del Ministerio de Medio Ambiente y Agua, ha septiembre del 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_rioprincipal_1ec55f41`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-65.661654, -18.666084, -64.28021, -17.572674]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criomizque_rioprincipal_1ec55f41`).
[^metadata]: Metadatos de geonode:criomizque_rioprincipal_1ec55f41 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criomizque_rioprincipal_1ec55f41/datapackage.json`).
