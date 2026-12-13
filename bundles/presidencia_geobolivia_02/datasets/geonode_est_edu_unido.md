---
type: "Dataset"
title: "est_edu_unido"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/metadata.json"
    title: "Metadatos de geonode:est_edu_unido en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "est_edu_unido"
    alt_label:
      - "geonode:est_edu_unido"
      - "geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5088739
      sha256: "bef89deabf0ad0a3130b65c18f9833593c37d2386141ccfc454ae082715e4bc3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 68053305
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.565384, -22.851828, -57.705089, -10.002658]
---

# est_edu_unido

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:est_edu_unido`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63253
- **Extensión WGS84:** `[-69.565384, -22.851828, -57.705089, -10.002658]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_est_edu_unido`).
[^metadata]: Metadatos de geonode:est_edu_unido en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_est_edu_unido/datapackage.json`).
