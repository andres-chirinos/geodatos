---
type: "Dataset"
title: "Potencial_biomasa"
description: "Capa vectorial geonode:Potencial_biomasa de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/metadata.json"
    title: "Metadatos de geonode:Potencial_biomasa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Potencial_biomasa"
    alt_label:
      - "geonode:Potencial_biomasa"
      - "geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49395
      sha256: "d3fc6074d9dff109b602f673d0f75b51cec60b3b9421f317da57f3261d250481"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98381
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43324
      sha256: "fc5dd164406011ed92f32207164a4d161cd73418a5b0ace1e1e718ed88756c3e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640762, -22.896133, -57.458096, -9.680567]
---

# Potencial_biomasa

Capa vectorial geonode:Potencial_biomasa de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Potencial_biomasa`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.640762, -22.896133, -57.458096, -9.680567]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_potencial_biomasa`).
[^metadata]: Metadatos de geonode:Potencial_biomasa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_potencial_biomasa/datapackage.json`).
