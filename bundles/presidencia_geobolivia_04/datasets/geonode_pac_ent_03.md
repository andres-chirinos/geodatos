---
type: "Dataset"
title: "pac_ent_03"
description: "Capa vectorial geonode:pac_ent_03 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/metadata.json"
    title: "Metadatos de geonode:pac_ent_03 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pac_ent_03"
    alt_label:
      - "geonode:pac_ent_03"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12516
      sha256: "90a8e6750315c0b5cc34ed635f9a73904a91007b3fd39d029118145b40ffd707"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 38501
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25770
      sha256: "111e0bde897d0a95a7ea7f394fb93a00e322d24de620341e907b9698b81ab654"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.774249, -22.73413, -57.801591, -10.8115]
---

# pac_ent_03

Capa vectorial geonode:pac_ent_03 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pac_ent_03`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-68.774249, -22.73413, -57.801591, -10.8115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pac_ent_03`).
[^metadata]: Metadatos de geonode:pac_ent_03 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pac_ent_03/datapackage.json`).
