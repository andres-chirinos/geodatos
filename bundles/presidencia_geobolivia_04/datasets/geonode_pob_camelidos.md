---
type: "Dataset"
title: "pob_camelidos"
description: "Capa vectorial geonode:pob_camelidos de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/metadata.json"
    title: "Metadatos de geonode:pob_camelidos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pob_camelidos"
    alt_label:
      - "geonode:pob_camelidos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3683237
      sha256: "f0d9bc0799872ff9ec116d6cecdd1761de92f7930c8a057b91d41380bcb904f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10395552
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 556695
      sha256: "3839a9f46207afaba24c7317b03c0e38381a714dffe0b175a9b409d6185acd56"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.636926, -13.759624]
---

# pob_camelidos

Capa vectorial geonode:pob_camelidos de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pob_camelidos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 150
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.636926, -13.759624]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_camelidos`).
[^metadata]: Metadatos de geonode:pob_camelidos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_camelidos/datapackage.json`).
