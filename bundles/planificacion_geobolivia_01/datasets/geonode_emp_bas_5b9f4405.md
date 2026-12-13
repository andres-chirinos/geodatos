---
type: "Dataset"
title: "Emp bas"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/metadata.json"
    title: "Metadatos de geonode:emp_bas_5b9f4405 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Emp bas"
    alt_label:
      - "geonode:emp_bas_5b9f4405"
      - "geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5121
      sha256: "d9b00e2ae7354d8c9f8df8157325c3c99f4cc046c6c2cbbbbddb7ebe1382b822"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10956
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18880
      sha256: "5823c42166117bc501e0446ce6059beef767e44d592f84186be68cf43e7e7e36"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.039043, -21.77741, -64.915058, -14.42306]
---

# Emp bas

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:emp_bas_5b9f4405`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 30
- **Extensión WGS84:** `[-69.039043, -21.77741, -64.915058, -14.42306]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_emp_bas_5b9f4405`).
[^metadata]: Metadatos de geonode:emp_bas_5b9f4405 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_emp_bas_5b9f4405/datapackage.json`).
