---
type: "Dataset"
title: "frec_helada_torotoro"
description: "Capa vectorial geonode:frec_helada_torotoro de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/metadata.json"
    title: "Metadatos de geonode:frec_helada_torotoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "frec_helada_torotoro"
    alt_label:
      - "geonode:frec_helada_torotoro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50241
      sha256: "a0e174c8685cd3076585777b1ea9eb89926cf4302ed05d6c584d9a59a8535453"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 103318
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 30576
      sha256: "b85953eb0d2f6363789981410b1fd421965397926abbdb3d18631bae69fc084f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997674, -18.478438, -65.310186, -17.937867]
---

# frec_helada_torotoro

Capa vectorial geonode:frec_helada_torotoro de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:frec_helada_torotoro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.997674, -18.478438, -65.310186, -17.937867]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_frec_helada_torotoro`).
[^metadata]: Metadatos de geonode:frec_helada_torotoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_frec_helada_torotoro/datapackage.json`).
