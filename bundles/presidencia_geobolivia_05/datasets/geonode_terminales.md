---
type: "Dataset"
title: "Localización de terminales de Buses Departamentales_ 2024"
description: "Información geográfica de la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2024, información de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes (ATT)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/metadata.json"
    title: "Metadatos de geonode:terminales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de terminales de Buses Departamentales_ 2024"
    alt_label:
      - "geonode:terminales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_terminales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4777
      sha256: "9768c31680798b5096c8c046e77529c603d117c970a90ecd9c2755b375ac4de9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5259
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_terminales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18303
      sha256: "d5c8d157951191ece81cad3f6a0143e8b62ff564936ff2b450d7bfa0814f16d6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.17721, -22.0768, -63.161789, -14.834409]
---

# Localización de terminales de Buses Departamentales_ 2024

Información geográfica de la localización de terminales de buses departamentales en el Estado Plurinacional de Bolivia hasta el año 2024, información de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes (ATT).

## Ficha técnica

- **Capa original:** `geonode:terminales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_terminales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-68.17721, -22.0768, -63.161789, -14.834409]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_terminales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_terminales`).
[^metadata]: Metadatos de geonode:terminales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_terminales/datapackage.json`).
