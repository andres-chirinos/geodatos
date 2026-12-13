---
type: "Dataset"
title: "ileximbricata"
description: "Capa vectorial geonode:ileximbricata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/metadata.json"
    title: "Metadatos de geonode:ileximbricata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ileximbricata"
    alt_label:
      - "geonode:ileximbricata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3602
      sha256: "1a1bdd56c70e0434e0b8c5711fdeb5afbde727462b124834d9bc4d758c1fae3c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23340
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17848
      sha256: "d3e60f1c40071c775d81de209409d8378c1c47871b71ffe2936dec41cbf2ac63"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.674995, -16.316664, -67.833327, -10.066664]
---

# ileximbricata

Capa vectorial geonode:ileximbricata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ileximbricata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-75.674995, -16.316664, -67.833327, -10.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ileximbricata`).
[^metadata]: Metadatos de geonode:ileximbricata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ileximbricata/datapackage.json`).
