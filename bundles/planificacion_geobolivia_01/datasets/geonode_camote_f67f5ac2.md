---
type: "Dataset"
title: "Camote"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/metadata.json"
    title: "Metadatos de geonode:camote_f67f5ac2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Camote"
    alt_label:
      - "geonode:camote_f67f5ac2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 251453
      sha256: "a7a81b2d1e9adfff9043fabf4cf79fba95c7c69252f3cf7ef6d47d4a45ab3ef8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 473083
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41668
      sha256: "71ba5d61239d8d11250d9d3ac95b49cc67325669f7ec355af6e9c686854e46ee"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.806746, -21.955792, -59.495754, -13.47609]
---

# Camote

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:camote_f67f5ac2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-68.806746, -21.955792, -59.495754, -13.47609]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camote_f67f5ac2`).
[^metadata]: Metadatos de geonode:camote_f67f5ac2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camote_f67f5ac2/datapackage.json`).
