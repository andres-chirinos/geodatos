---
type: "Dataset"
title: "Isotermas30"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/metadata.json"
    title: "Metadatos de geonode:isotermas30_3e00d71d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas30"
    alt_label:
      - "geonode:isotermas30_3e00d71d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62413
      sha256: "7161c22ef43779bacd907346a919c3b85a71285e533b66e45e508197a72d36bb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117406
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53533
      sha256: "11d12b0d6d84dfb9d6102dc963d79b8b86bbb7dc0b3e2714f428a1018d59f475"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.591809, -22.88667, -57.869075, -10.324897]
---

# Isotermas30

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:isotermas30_3e00d71d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.591809, -22.88667, -57.869075, -10.324897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_isotermas30_3e00d71d`).
[^metadata]: Metadatos de geonode:isotermas30_3e00d71d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_isotermas30_3e00d71d/datapackage.json`).
