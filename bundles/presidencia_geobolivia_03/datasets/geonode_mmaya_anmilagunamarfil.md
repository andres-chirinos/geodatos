---
type: "Dataset"
title: "Área Natural de Manejo Integrado Municipal Laguna Marfil - GAM San Ignacio de Velasco"
description: "Información geográfica del Área Natural de Manejo Integrado Municipal Laguna Marfil, creada por la Ley Autonómica Municipal Nº 448/2020 de fecha 11 de septiembre de 2020. Ubicada en el Distrito 11, al noreste del municipio de San Ignacio de Velasco del departamento de Santa Cruz."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/metadata.json"
    title: "Metadatos de geonode:mmaya_anmilagunamarfil en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Natural de Manejo Integrado Municipal Laguna Marfil - GAM San Ignacio de Velasco"
    alt_label:
      - "geonode:mmaya_anmilagunamarfil"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10223
      sha256: "579870bc0a853b4cbce252de817aabc02b316dd7e2d33fb1498b714f02308034"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10390
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22348
      sha256: "2a6168447f8917430efc499943194e2224295799e6e413bed72246134f7bc0a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.510422, -15.6804, -60.224343, -15.288839]
---

# Área Natural de Manejo Integrado Municipal Laguna Marfil - GAM San Ignacio de Velasco

Información geográfica del Área Natural de Manejo Integrado Municipal Laguna Marfil, creada por la Ley Autonómica Municipal Nº 448/2020 de fecha 11 de septiembre de 2020. Ubicada en el Distrito 11, al noreste del municipio de San Ignacio de Velasco del departamento de Santa Cruz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_anmilagunamarfil`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-60.510422, -15.6804, -60.224343, -15.288839]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_anmilagunamarfil`).
[^metadata]: Metadatos de geonode:mmaya_anmilagunamarfil en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_anmilagunamarfil/datapackage.json`).
