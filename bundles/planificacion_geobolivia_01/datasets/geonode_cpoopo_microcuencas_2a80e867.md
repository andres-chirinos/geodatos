---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia"
description: "Información geoespacial de las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/metadata.json"
    title: "Metadatos de geonode:cpoopo_microcuencas_2a80e867 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia"
    alt_label:
      - "geonode:cpoopo_microcuencas_2a80e867"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 405481
      sha256: "dd0aecd10418170be490e49c4f8948d016fcdcc71c24ada3d68028e7b48dee4c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1146502
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130143
      sha256: "c731cf238f1eaaf5e5c250e2b0e3952bb007662dde1c7d442e031a644a55fd96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -20.015099, -66.343821, -17.134192]
---

# Plan Director Cuenca Lago Poopó - Cuencas Nivel 5, Bolivia

Información geoespacial de las cuencas hidrográficas nivel 5 en la cuenca del Lago Poopó, que es parte del Plan Director. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_microcuencas_2a80e867`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-68.063776, -20.015099, -66.343821, -17.134192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_microcuencas_2a80e867`).
[^metadata]: Metadatos de geonode:cpoopo_microcuencas_2a80e867 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_microcuencas_2a80e867/datapackage.json`).
