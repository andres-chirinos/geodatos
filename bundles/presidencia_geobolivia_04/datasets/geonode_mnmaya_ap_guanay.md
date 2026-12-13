---
type: "Dataset"
title: "Área Protegida Municipal Guanay - GAM Guanay"
description: "Información geográfica del Área Protegida Municipal Guanay, creada por la Ley Municipal Nº 002 de 02 de abril de 2024, con el fin de lograr la protección de los bosques húmedos montanos y submontanos como recolectores de agua muy importantes para el almacenamiento y garantizar agua de calidad y can…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/metadata.json"
    title: "Metadatos de geonode:mnmaya_ap_guanay en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Guanay - GAM Guanay"
    alt_label:
      - "geonode:mnmaya_ap_guanay"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24387
      sha256: "88cd117a227073b0014b6d758e95a5ec670cff4e3af25ff4179c173f1b8f6962"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60579
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34689
      sha256: "7e12ff8e8a5490fa778daa7dbd7e063dd256b87795f6253642b93e20693c59d5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.130382, -15.549946, -67.787616, -15.257078]
---

# Área Protegida Municipal Guanay - GAM Guanay

Información geográfica del Área Protegida Municipal Guanay, creada por la Ley Municipal Nº 002 de 02 de abril de 2024, con el fin de lograr la protección de los bosques húmedos montanos y submontanos como recolectores de agua muy importantes para el almacenamiento y garantizar agua de calidad y cantidad para las comunidades pertenecientes al municipio de Guanay.

## Ficha técnica

- **Capa original:** `geonode:mnmaya_ap_guanay`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.130382, -15.549946, -67.787616, -15.257078]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mnmaya_ap_guanay`).
[^metadata]: Metadatos de geonode:mnmaya_ap_guanay en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mnmaya_ap_guanay/datapackage.json`).
