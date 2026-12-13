---
type: "Dataset"
title: "Line_AT"
description: "Capa vectorial geonode:Line_AT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_at"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_line_at)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/metadata.json"
    title: "Metadatos de geonode:Line_AT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Line_AT"
    alt_label:
      - "geonode:Line_AT"
      - "geodatosbolivia_mhe_geoportal_geonode_line_at"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_at/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 175751
      sha256: "e307d10b9f8a76aac9948c599f4954272de5c520de2eda7945241021b3784e56"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_at/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1890167
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_at/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 59843
      sha256: "86d2ad36e0d162049ad04c85c346ff298c99e54ccfd06b4fb1696d36bd7990c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.678626, -19.231677, -66.576585, -16.888454]
---

# Line_AT

Capa vectorial geonode:Line_AT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Line_AT`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_line_at`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_at)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1985
- **Extensión WGS84:** `[-67.678626, -19.231677, -66.576585, -16.888454]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_line_at) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_at`).
[^metadata]: Metadatos de geonode:Line_AT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_at/datapackage.json`).
