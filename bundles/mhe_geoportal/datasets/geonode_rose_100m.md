---
type: "Dataset"
title: "ROSE_100m"
description: "Capa vectorial geonode:ROSE_100m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_100m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_rose_100m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/metadata.json"
    title: "Metadatos de geonode:ROSE_100m en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ROSE_100m"
    alt_label:
      - "geonode:ROSE_100m"
      - "geodatosbolivia_mhe_geoportal_geonode_rose_100m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_100m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 40580620
      sha256: "ce59039299c64c6a016091f86801e2e8e2964ddfee34a9bd79e027624782d2a1"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_100m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 879079356
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_rose_100m/dataset.pmtiles"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.632, -22.895, -57.464, -12.923]
---

# ROSE_100m

Capa vectorial geonode:ROSE_100m de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ROSE_100m`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_rose_100m`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_100m)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.632, -22.895, -57.464, -12.923]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_rose_100m) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_rose_100m`).
[^metadata]: Metadatos de geonode:ROSE_100m en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_rose_100m/datapackage.json`).
