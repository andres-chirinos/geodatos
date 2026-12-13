---
type: "Dataset"
title: "carolliamanu"
description: "Capa vectorial geonode:carolliamanu de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/metadata.json"
    title: "Metadatos de geonode:carolliamanu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "carolliamanu"
    alt_label:
      - "geonode:carolliamanu"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 269397
      sha256: "52b6df7ef9b3ce7fd138b8e50af5a14f2d1f36dd0b992fb7970ee0704b57e3ff"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6539839
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 295895
      sha256: "e98682fe40362aaadeaf189f59cbc2a7ccc0e1fa74080cea3af66ea44a1da6e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.974995, -18.058331, -63.816661, -4.424997]
---

# carolliamanu

Capa vectorial geonode:carolliamanu de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:carolliamanu`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11616
- **Extensión WGS84:** `[-79.974995, -18.058331, -63.816661, -4.424997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carolliamanu`).
[^metadata]: Metadatos de geonode:carolliamanu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carolliamanu/datapackage.json`).
