---
type: "Dataset"
title: "Mapa de altitudes de Bolivia_ 2002"
description: "El presente mapa fue desarrollado con base en el mapa de curvas de nivel recopilado del Instituto Geográfico Militar. Los pisos altitudinales fueron clasificados según la clasificación de las zonas de vida de Holdridge (1977), tales como: Nival, Subalpino, Montano, Montano bajo, Premontano, Piedemo…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/metadata.json"
    title: "Metadatos de geonode:pisoaltitudinal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de altitudes de Bolivia_ 2002"
    alt_label:
      - "geonode:pisoaltitudinal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 583675
      sha256: "149966e10f736a2a7696818ed31c7cbcb74548782b9fa36bad81194e38bf09da"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1530469
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 230278
      sha256: "d9bde2e7574b305a80fa94edf11a8b4580c6074554e92d357f77f8dbc2c9ee52"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# Mapa de altitudes de Bolivia_ 2002

El presente mapa fue desarrollado con base en el mapa de curvas de nivel recopilado del Instituto Geográfico Militar. Los pisos altitudinales fueron clasificados según la clasificación de las zonas de vida de Holdridge (1977), tales como: Nival, Subalpino, Montano, Montano bajo, Premontano, Piedemonte y Llanura que van desde mayor a 4500 y menor a 400 msnmm. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:pisoaltitudinal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 396
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pisoaltitudinal`).
[^metadata]: Metadatos de geonode:pisoaltitudinal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pisoaltitudinal/datapackage.json`).
