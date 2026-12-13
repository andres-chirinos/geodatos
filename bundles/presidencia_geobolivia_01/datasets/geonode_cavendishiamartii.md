---
type: "Dataset"
title: "cavendishiamartii"
description: "Capa vectorial geonode:cavendishiamartii de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/metadata.json"
    title: "Metadatos de geonode:cavendishiamartii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "cavendishiamartii"
    alt_label:
      - "geonode:cavendishiamartii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 181561
      sha256: "0b6ef2692a973de1a897ae1c4ef6bce335a0b1e41b17ec447635027d3a0e166d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5199218
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 223495
      sha256: "f8d70b779a6c48dc7295ee14fd848d4bd8335142d3e4d011ee18079d86641320"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.541661, -18.108331, -64.008327, -7.099997]
---

# cavendishiamartii

Capa vectorial geonode:cavendishiamartii de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:cavendishiamartii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6988
- **Extensión WGS84:** `[-77.541661, -18.108331, -64.008327, -7.099997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cavendishiamartii`).
[^metadata]: Metadatos de geonode:cavendishiamartii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cavendishiamartii/datapackage.json`).
