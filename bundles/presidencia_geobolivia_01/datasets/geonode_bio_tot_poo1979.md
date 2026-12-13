---
type: "Dataset"
title: "bio_tot_poo1979"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/metadata.json"
    title: "Metadatos de geonode:bio_tot_poo1979 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bio_tot_poo1979"
    alt_label:
      - "geonode:bio_tot_poo1979"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 463853
      sha256: "8df5aed37621e97b568feb050f1a2ee9d752ed48aa782b01cf6838fbdba4e48b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1166438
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.313584, -19.134623, -66.840629, -18.024074]
---

# bio_tot_poo1979

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bio_tot_poo1979`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.313584, -19.134623, -66.840629, -18.024074]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo1979`).
[^metadata]: Metadatos de geonode:bio_tot_poo1979 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo1979/datapackage.json`).
