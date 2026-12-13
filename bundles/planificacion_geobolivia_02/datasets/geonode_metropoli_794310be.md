---
type: "Dataset"
title: "Área metropolitana de La Paz"
description: "Información geoespacial del Área Metropolitana de La Paz (AMLP) comprendida por las ciudades de La Paz y El Alto que constituye el asentamiento urbano más importante de Bolivia, con una alta concentración de las actividades financieras y económicas. Siendo La Paz está centralizada la mayoría de la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/metadata.json"
    title: "Metadatos de geonode:metropoli_794310be en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área metropolitana de La Paz"
    alt_label:
      - "geonode:metropoli_794310be"
      - "geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21539
      sha256: "30221fd8298dcdb1b03f0f69c2c89468f2b8487b31fa1bddbb686f84b3b7dc0d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48949
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41014
      sha256: "0d9b4ddce7b8c374c0d16f7868e62509c3109fd1127cd4e1bdff7846d7f20e44"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.38778, -16.69954, -67.950851, -16.436719]
---

# Área metropolitana de La Paz

Información geoespacial del Área Metropolitana de La Paz (AMLP) comprendida por las ciudades de La Paz y El Alto que constituye el asentamiento urbano más importante de Bolivia, con una alta concentración de las actividades financieras y económicas. Siendo La Paz está centralizada la mayoría de la administración pública de Bolivia. Elaborado por el Instituto francés de Investigación para el Desarrollo (IRD).

## Ficha técnica

- **Capa original:** `geonode:metropoli_794310be`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.38778, -16.69954, -67.950851, -16.436719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_metropoli_794310be`).
[^metadata]: Metadatos de geonode:metropoli_794310be en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_metropoli_794310be/datapackage.json`).
