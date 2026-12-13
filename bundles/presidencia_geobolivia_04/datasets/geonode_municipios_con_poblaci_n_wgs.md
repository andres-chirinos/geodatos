---
type: "Dataset"
title: "Municipios_con_Poblaci_n_WGS"
description: "Capa vectorial geonode:Municipios_con_Poblaci_n_WGS de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/metadata.json"
    title: "Metadatos de geonode:Municipios_con_Poblaci_n_WGS en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios_con_Poblaci_n_WGS"
    alt_label:
      - "geonode:Municipios_con_Poblaci_n_WGS"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7567494
      sha256: "2de8c8ca613d84b50fe3e28aab03e22c2a22ce817dc8b2f16a6e09917a0262f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25266559
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1844152
      sha256: "f37c189eb651277ec11a1fe96952f6392a376fc5b77ef9b8247fc39affc9bd03"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Municipios_con_Poblaci_n_WGS

Capa vectorial geonode:Municipios_con_Poblaci_n_WGS de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Municipios_con_Poblaci_n_WGS`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_con_poblaci_n_wgs`).
[^metadata]: Metadatos de geonode:Municipios_con_Poblaci_n_WGS en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_con_poblaci_n_wgs/datapackage.json`).
