---
type: "Dataset"
title: "justiciasteinbachiorum"
description: "Capa vectorial geonode:justiciasteinbachiorum de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/metadata.json"
    title: "Metadatos de geonode:justiciasteinbachiorum en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciasteinbachiorum"
    alt_label:
      - "geonode:justiciasteinbachiorum"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4862
      sha256: "9ca7bdf3db0dba3fb5afda71ab630e11fa5500728b90c4243d9a83b1d839327b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56360
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24497
      sha256: "32515659865014a15405cf25bbacf0689c84c456cd41e0c0465a0dc2ff18ca30"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.966661, -17.924998, -64.216661, -17.516664]
---

# justiciasteinbachiorum

Capa vectorial geonode:justiciasteinbachiorum de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciasteinbachiorum`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-64.966661, -17.924998, -64.216661, -17.516664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciasteinbachiorum`).
[^metadata]: Metadatos de geonode:justiciasteinbachiorum en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciasteinbachiorum/datapackage.json`).
