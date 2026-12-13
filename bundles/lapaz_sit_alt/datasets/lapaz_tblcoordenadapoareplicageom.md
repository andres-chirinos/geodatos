---
type: "Dataset"
title: "tblCoordenadaPOAReplicaGeom"
description: "Capa vectorial lapaz:tblCoordenadaPOAReplicaGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/metadata.json"
    title: "Metadatos de lapaz:tblCoordenadaPOAReplicaGeom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "tblCoordenadaPOAReplicaGeom"
    alt_label:
      - "lapaz:tblCoordenadaPOAReplicaGeom"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50342
      sha256: "5733aafd04b8b789e11ee0a1db5360a0bc43b61d1c6e194367fa1e46b8927983"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 299850
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38455
      sha256: "4bcc4106d85aee9de2aebd3f77650ad9db5f77783bd76aeecefc5f1f937b0976"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170886, -16.594293, -67.676698, -15.778711]
---

# tblCoordenadaPOAReplicaGeom

Capa vectorial lapaz:tblCoordenadaPOAReplicaGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:tblCoordenadaPOAReplicaGeom`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 729
- **Extensión WGS84:** `[-68.170886, -16.594293, -67.676698, -15.778711]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_tblcoordenadapoareplicageom`).
[^metadata]: Metadatos de lapaz:tblCoordenadaPOAReplicaGeom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_tblcoordenadapoareplicageom/datapackage.json`).
