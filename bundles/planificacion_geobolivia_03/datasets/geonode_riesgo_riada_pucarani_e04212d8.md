---
type: "Dataset"
title: "Riesgo riada pucarani"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/metadata.json"
    title: "Metadatos de geonode:riesgo_riada_pucarani_e04212d8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo riada pucarani"
    alt_label:
      - "geonode:riesgo_riada_pucarani_e04212d8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21848
      sha256: "2da37ecd5949a1f4bda6252a656cc573ea4e6b4bd0c0955b6e4dc04d402649a4"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47219
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40494
      sha256: "4c1e8ec6b1ccb0788249e5139569b711aa4c76170d42dc89dd63c5cf097d350d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.700742, -16.52276, -68.282355, -16.302626]
---

# Riesgo riada pucarani

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:riesgo_riada_pucarani_e04212d8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.700742, -16.52276, -68.282355, -16.302626]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgo_riada_pucarani_e04212d8`).
[^metadata]: Metadatos de geonode:riesgo_riada_pucarani_e04212d8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgo_riada_pucarani_e04212d8/datapackage.json`).
