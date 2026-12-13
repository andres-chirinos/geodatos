---
type: "Dataset"
title: "Subestaciones_SIN_AGO_20230"
description: "Capa vectorial geonode:Subestaciones_SIN_AGO_20230 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/metadata.json"
    title: "Metadatos de geonode:Subestaciones_SIN_AGO_20230 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Subestaciones_SIN_AGO_20230"
    alt_label:
      - "geonode:Subestaciones_SIN_AGO_20230"
      - "geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15363
      sha256: "ce814f516334705759c0df43a7f060d24302ee81d8772dc12ca9597c41f66501"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60061
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25682
      sha256: "562aa269d9d06e25ed76d29665afac17ac0085bdb0a6ee5f1c3d9cdc34997a89"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.034084, -22.707287, -62.519399, -13.747522]
---

# Subestaciones_SIN_AGO_20230

Capa vectorial geonode:Subestaciones_SIN_AGO_20230 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Subestaciones_SIN_AGO_20230`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 226
- **Extensión WGS84:** `[-69.034084, -22.707287, -62.519399, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_sin_ago_20230`).
[^metadata]: Metadatos de geonode:Subestaciones_SIN_AGO_20230 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_sin_ago_20230/datapackage.json`).
