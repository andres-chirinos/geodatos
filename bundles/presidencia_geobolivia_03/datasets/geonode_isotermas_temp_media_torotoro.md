---
type: "Dataset"
title: "isotermas_temp_media_torotoro"
description: "Capa vectorial geonode:isotermas_temp_media_torotoro de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/metadata.json"
    title: "Metadatos de geonode:isotermas_temp_media_torotoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "isotermas_temp_media_torotoro"
    alt_label:
      - "geonode:isotermas_temp_media_torotoro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54677
      sha256: "8abd32f6856a44a9c81053b16d11d9825b002922ef25503684044f1d0c2be930"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 103432
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29738
      sha256: "b6b440ee7c9823b9a95ead8770eb1dec3dd1e30045ee7530f37a696d9ea2cae4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.998092, -18.480624, -65.307081, -17.950263]
---

# isotermas_temp_media_torotoro

Capa vectorial geonode:isotermas_temp_media_torotoro de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:isotermas_temp_media_torotoro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-65.998092, -18.480624, -65.307081, -17.950263]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_isotermas_temp_media_torotoro`).
[^metadata]: Metadatos de geonode:isotermas_temp_media_torotoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_isotermas_temp_media_torotoro/datapackage.json`).
