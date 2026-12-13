---
type: "Dataset"
title: "phylloscartesparkeri"
description: "Capa vectorial geonode:phylloscartesparkeri de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/metadata.json"
    title: "Metadatos de geonode:phylloscartesparkeri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phylloscartesparkeri"
    alt_label:
      - "geonode:phylloscartesparkeri"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94060
      sha256: "94f781d2354d568d2155099544ec3ca53395d3467365ac8c6e69d601a6fbdf80"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2161396
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 117933
      sha256: "b55d0a9ce2bcd7f5d32db4cdcbb2a72a9644a117aa89db0951e76aa9edb7340d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.524995, -15.433331, -66.908327, -9.891664]
---

# phylloscartesparkeri

Capa vectorial geonode:phylloscartesparkeri de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phylloscartesparkeri`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3068
- **Extensión WGS84:** `[-75.524995, -15.433331, -66.908327, -9.891664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phylloscartesparkeri`).
[^metadata]: Metadatos de geonode:phylloscartesparkeri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phylloscartesparkeri/datapackage.json`).
