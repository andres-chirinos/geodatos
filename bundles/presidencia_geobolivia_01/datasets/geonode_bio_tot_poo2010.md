---
type: "Dataset"
title: "bio_tot_poo2010"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/metadata.json"
    title: "Metadatos de geonode:bio_tot_poo2010 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bio_tot_poo2010"
    alt_label:
      - "geonode:bio_tot_poo2010"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4174635
      sha256: "c7285547d0860f3f16a751977ff979bde648e1814858b312e7c482c4cae525d8"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10898991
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.331756, -18.605185, -67.030184, -18.005195]
---

# bio_tot_poo2010

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bio_tot_poo2010`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.331756, -18.605185, -67.030184, -18.005195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bio_tot_poo2010`).
[^metadata]: Metadatos de geonode:bio_tot_poo2010 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bio_tot_poo2010/datapackage.json`).
