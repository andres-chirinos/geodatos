---
type: "Dataset"
title: "lim_pro_pe"
description: "Capa vectorial geonode:lim_pro_pe de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/metadata.json"
    title: "Metadatos de geonode:lim_pro_pe en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "lim_pro_pe"
    alt_label:
      - "geonode:lim_pro_pe"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 782032
      sha256: "63a070f9b594dfeed2c70ddd0d6955727f3465539f3a457077a6b6d712e7c3e6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1899855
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118092, -18.350928, -68.814217, -13.003926]
---

# lim_pro_pe

Capa vectorial geonode:lim_pro_pe de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:lim_pro_pe`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-71.118092, -18.350928, -68.814217, -13.003926]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lim_pro_pe`).
[^metadata]: Metadatos de geonode:lim_pro_pe en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lim_pro_pe/datapackage.json`).
