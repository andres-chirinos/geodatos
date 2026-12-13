---
type: "Dataset"
title: "fc_avc_0206_1208"
description: "Capa vectorial geonode:fc_avc_0206_1208 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/metadata.json"
    title: "Metadatos de geonode:fc_avc_0206_1208 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fc_avc_0206_1208"
    alt_label:
      - "geonode:fc_avc_0206_1208"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12758
      sha256: "3dcb686c4e05c8278048cedc4e3273d15450b66274af00bdee9086f37b3f60aa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49830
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.73545, -21.98691, -58.26737, -10.92842]
---

# fc_avc_0206_1208

Capa vectorial geonode:fc_avc_0206_1208 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fc_avc_0206_1208`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 119
- **Extensión WGS84:** `[-68.73545, -21.98691, -58.26737, -10.92842]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fc_avc_0206_1208`).
[^metadata]: Metadatos de geonode:fc_avc_0206_1208 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fc_avc_0206_1208/datapackage.json`).
