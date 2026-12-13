---
type: "Dataset"
title: "isotermas_temp_media_sacaca"
description: "Capa vectorial geonode:isotermas_temp_media_sacaca de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/metadata.json"
    title: "Metadatos de geonode:isotermas_temp_media_sacaca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "isotermas_temp_media_sacaca"
    alt_label:
      - "geonode:isotermas_temp_media_sacaca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 39645
      sha256: "237e070d75da912f6e9a6f80b8f8a53cf3369b7bac3bc3dcbb632f30936669d6"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78075
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34498
      sha256: "7207bd72388cc9e5392b9773db10459bab9fa797923914c1e7d8cdd51e3ae80d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.5677, -18.425592, -66.200829, -17.902955]
---

# isotermas_temp_media_sacaca

Capa vectorial geonode:isotermas_temp_media_sacaca de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:isotermas_temp_media_sacaca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.5677, -18.425592, -66.200829, -17.902955]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_sacaca`).
[^metadata]: Metadatos de geonode:isotermas_temp_media_sacaca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_sacaca/datapackage.json`).
