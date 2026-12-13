---
type: "Dataset"
title: "Thibaudiaaxillaris"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/metadata.json"
    title: "Metadatos de geonode:thibaudiaaxillaris_04fde2c2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Thibaudiaaxillaris"
    alt_label:
      - "geonode:thibaudiaaxillaris_04fde2c2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2911
      sha256: "02051fcfe04f8db6f4e23bcd3096a1fc2c15c7d02c8b1ba02ba9d5efe3d3b81b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5528
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18601
      sha256: "50800f81ae1caf58ac970384638788a3ceb5ac20c64a641d195fb3bb7f5ce953"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.716661, -15.483331, -68.658328, -15.408331]
---

# Thibaudiaaxillaris

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:thibaudiaaxillaris_04fde2c2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.716661, -15.483331, -68.658328, -15.408331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_thibaudiaaxillaris_04fde2c2`).
[^metadata]: Metadatos de geonode:thibaudiaaxillaris_04fde2c2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_thibaudiaaxillaris_04fde2c2/datapackage.json`).
