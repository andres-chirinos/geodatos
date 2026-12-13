---
type: "Dataset"
title: "colostethustrilineatus"
description: "Capa vectorial geonode:colostethustrilineatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/metadata.json"
    title: "Metadatos de geonode:colostethustrilineatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "colostethustrilineatus"
    alt_label:
      - "geonode:colostethustrilineatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 574367
      sha256: "d43978430b30352aa33a5fda43c19b9bca3c98cb87e25e347d37e1e7e4d19f69"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16025327
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 967130
      sha256: "a3f0aa1abad0f58256c1f8c0a6b1734555eb965173c590f4b317ef64a70d962f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.699995, -18.458331, -62.658327, -2.441664]
---

# colostethustrilineatus

Capa vectorial geonode:colostethustrilineatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:colostethustrilineatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22696
- **Extensión WGS84:** `[-78.699995, -18.458331, -62.658327, -2.441664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_colostethustrilineatus`).
[^metadata]: Metadatos de geonode:colostethustrilineatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_colostethustrilineatus/datapackage.json`).
