---
type: "Dataset"
title: "equipamientosUrbanos"
description: "Equipamientos Urbanos del Gobierno Autónomo Municipal de Colcapirhua"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "colcapirhua_geoportal"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/metadata.json"
    title: "Metadatos de Planificacion:equipamientosUrbanos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "equipamientosUrbanos"
    alt_label:
      - "Planificacion:equipamientosUrbanos"
      - "geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8517
      sha256: "ba28348769f4ad77b45e8affbb371f2f79a815de73dd44749a4b5cadc3d50845"
    - ref: "https://archive.org/download/geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18952
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/colcapirhua_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Gobierno Municipal de Colcapirhua"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.250278, -17.403082, -66.213063, -17.36418]
---

# equipamientosUrbanos

Equipamientos Urbanos del Gobierno Autónomo Municipal de Colcapirhua

## Ficha técnica

- **Capa original:** `Planificacion:equipamientosUrbanos`[^metadata]
- **Fuente:** [Geoportal del Gobierno Municipal de Colcapirhua](../services/colcapirhua_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos`](https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-66.250278, -17.403082, -66.213063, -17.36418]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos) (`https://archive.org/details/geodatosbolivia_colcapirhua_geoportal_planificacion_equipamientosurbanos`).
[^metadata]: Metadatos de Planificacion:equipamientosUrbanos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/colcapirhua_geoportal/planificacion_equipamientosurbanos/datapackage.json`).
