---
type: "Dataset"
title: "mimosarevoluta"
description: "Capa vectorial geonode:mimosarevoluta de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/metadata.json"
    title: "Metadatos de geonode:mimosarevoluta en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mimosarevoluta"
    alt_label:
      - "geonode:mimosarevoluta"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 59543
      sha256: "738f1745879a5c9a5697a1d161feb2548d24edb50ee2ee251c1ffdfcf61b33af"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1314680
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 72996
      sha256: "fcb628eca16fbd11afc8f1c1da5124d26067f77d1063d409bab6d80c87f51806"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.649995, -18.208331, -63.733327, -5.65833]
---

# mimosarevoluta

Capa vectorial geonode:mimosarevoluta de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mimosarevoluta`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1892
- **Extensión WGS84:** `[-79.649995, -18.208331, -63.733327, -5.65833]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mimosarevoluta`).
[^metadata]: Metadatos de geonode:mimosarevoluta en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mimosarevoluta/datapackage.json`).
