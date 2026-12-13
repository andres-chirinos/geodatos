---
type: "Dataset"
title: "carp_ríos"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/metadata.json"
    title: "Metadatos de geonode:carp_ríos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "carp_ríos"
    alt_label:
      - "geonode:carp_ríos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 395603
      sha256: "a84276780d1b3b3bd314fb633e7137a894c2cb80301c32359792a7b03a944557"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 950851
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-59.670987, -19.692338, -57.0, -17.90157]
---

# carp_ríos

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:carp_ríos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 346
- **Extensión WGS84:** `[-59.670987, -19.692338, -57.0, -17.90157]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_r_os`).
[^metadata]: Metadatos de geonode:carp_ríos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_r_os/datapackage.json`).
