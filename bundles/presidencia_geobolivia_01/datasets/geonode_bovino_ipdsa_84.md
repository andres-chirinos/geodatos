---
type: "Dataset"
title: "bovino_ipdsa_84"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/metadata.json"
    title: "Metadatos de geonode:bovino_ipdsa_84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "bovino_ipdsa_84"
    alt_label:
      - "geonode:bovino_ipdsa_84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54553
      sha256: "b2efa62757b941acda4159274e2d1e87319cf9ab18ec726c3bc1fef12e193ffd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 713231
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.148712, -20.821537, -64.352224, -15.606837]
---

# bovino_ipdsa_84

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:bovino_ipdsa_84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 506
- **Extensión WGS84:** `[-69.148712, -20.821537, -64.352224, -15.606837]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bovino_ipdsa_84`).
[^metadata]: Metadatos de geonode:bovino_ipdsa_84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bovino_ipdsa_84/datapackage.json`).
