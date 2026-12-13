---
type: "Dataset"
title: "departamentos_bolivia"
description: "Capa vectorial geonode:departamentos_bolivia de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/metadata.json"
    title: "Metadatos de geonode:departamentos_bolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departamentos_bolivia"
    alt_label:
      - "geonode:departamentos_bolivia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2836632
      sha256: "781ab9a37f270ccb2193a7561952be923937b1d255c67f859278ac52ef3b8e85"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9084018
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 430110
      sha256: "5fb633462fc49caa2be9f774c01d8233df5496098f8db274d7c04d8fe2fe0964"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# departamentos_bolivia

Capa vectorial geonode:departamentos_bolivia de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:departamentos_bolivia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_departamentos_bolivia`).
[^metadata]: Metadatos de geonode:departamentos_bolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_departamentos_bolivia/datapackage.json`).
