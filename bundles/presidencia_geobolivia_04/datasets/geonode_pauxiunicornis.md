---
type: "Dataset"
title: "pauxiunicornis"
description: "Capa vectorial geonode:pauxiunicornis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/metadata.json"
    title: "Metadatos de geonode:pauxiunicornis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pauxiunicornis"
    alt_label:
      - "geonode:pauxiunicornis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49582
      sha256: "2ca08864e1c60f6554612033314452eda868f9807da2d312c94a5a46341180f7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1216696
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62873
      sha256: "6ea46726531f01759cb547e2fb3825ef9f58f9f4730cb979d7acb3c8af7fc327"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-74.849995, -18.024998, -63.516661, -9.066664]
---

# pauxiunicornis

Capa vectorial geonode:pauxiunicornis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pauxiunicornis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1412
- **Extensión WGS84:** `[-74.849995, -18.024998, -63.516661, -9.066664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pauxiunicornis`).
[^metadata]: Metadatos de geonode:pauxiunicornis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pauxiunicornis/datapackage.json`).
