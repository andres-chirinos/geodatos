---
type: "Dataset"
title: "LMTLSC"
description: "Capa vectorial geonode:LMTLSC de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlsc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtlsc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/metadata.json"
    title: "Metadatos de geonode:LMTLSC en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "LMTLSC"
    alt_label:
      - "geonode:LMTLSC"
      - "geodatosbolivia_mhe_geoportal_geonode_lmtlsc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlsc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 47877
      sha256: "dc3dbc170e161d5375187ce2bfa5f729228645e47796c2f0cb850093bb3c9c8c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlsc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 119292
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_lmtlsc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41214
      sha256: "59b2c6639cd38471a603f525bcc3846e1539c2a0d50ea7ea9c28abed2f0d982d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.27851, -21.839024, -66.99448, -20.483975]
---

# LMTLSC

Capa vectorial geonode:LMTLSC de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:LMTLSC`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_lmtlsc`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlsc)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 122
- **Extensión WGS84:** `[-68.27851, -21.839024, -66.99448, -20.483975]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_lmtlsc) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_lmtlsc`).
[^metadata]: Metadatos de geonode:LMTLSC en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_lmtlsc/datapackage.json`).
