---
type: "Dataset"
title: "cyatheaarnecornelii"
description: "Capa vectorial geonode:cyatheaarnecornelii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/metadata.json"
    title: "Metadatos de geonode:cyatheaarnecornelii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cyatheaarnecornelii"
    alt_label:
      - "geonode:cyatheaarnecornelii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3387
      sha256: "635324a7a510302754c04d64fb2bdeec0bc4116417a243ace06c7644930dfd30"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17924
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27565
      sha256: "1c7c4d7b50c7d1795f8a348f7324292db20419a0940ce554f39465ac17bf83a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.999994, -16.408331, -67.733327, -16.166664]
---

# cyatheaarnecornelii

Capa vectorial geonode:cyatheaarnecornelii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cyatheaarnecornelii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-67.999994, -16.408331, -67.733327, -16.166664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cyatheaarnecornelii`).
[^metadata]: Metadatos de geonode:cyatheaarnecornelii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cyatheaarnecornelii/datapackage.json`).
