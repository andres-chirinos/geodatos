---
type: "Dataset"
title: "ROSE_140m"
description: "Capa vectorial geonode:ROSE_140m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_140m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_rose_140m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/metadata.json"
    title: "Metadatos de geonode:ROSE_140m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ROSE_140m"
    alt_label:
      - "geonode:ROSE_140m"
      - "geodatosbolivia_mhe_geoportal_geonode_rose_140m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_140m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40562335
      sha256: "4b5a9191da04d0403a83c4196a7742fcf1397cb7ac88a232683fc1106034d7fa"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_140m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 879111086
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_140m/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21199890
      sha256: "a1ae62b723ae96465586c6b6d003bf04fea23ce2ef7e0ad4cf0a880182b10ea2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632, -22.895, -57.464, -12.923]
---

# ROSE_140m

Capa vectorial geonode:ROSE_140m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ROSE_140m`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_rose_140m`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_140m)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.632, -22.895, -57.464, -12.923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_rose_140m) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_140m`).
[^metadata]: Metadatos de geonode:ROSE_140m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_140m/datapackage.json`).
