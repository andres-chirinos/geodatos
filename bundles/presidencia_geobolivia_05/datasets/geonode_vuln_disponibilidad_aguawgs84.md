---
type: "Dataset"
title: "vuln_disponibilidad_aguawgs84"
description: "Capa vectorial geonode:vuln_disponibilidad_aguawgs84 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/metadata.json"
    title: "Metadatos de geonode:vuln_disponibilidad_aguawgs84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vuln_disponibilidad_aguawgs84"
    alt_label:
      - "geonode:vuln_disponibilidad_aguawgs84"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 219925
      sha256: "1a178265b585bb4796e364fcb3ecc29ec80912bd98aa7d84eb0049633d849e71"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 543848
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 76280
      sha256: "090fd9af4ce9a380f4d231392fecc8c5e7ccbcf8e4d9f88cf270b1bda7264a7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.904459, -16.219929, -68.493637, -15.853419]
---

# vuln_disponibilidad_aguawgs84

Capa vectorial geonode:vuln_disponibilidad_aguawgs84 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:vuln_disponibilidad_aguawgs84`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.904459, -16.219929, -68.493637, -15.853419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_disponibilidad_aguawgs84`).
[^metadata]: Metadatos de geonode:vuln_disponibilidad_aguawgs84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_disponibilidad_aguawgs84/datapackage.json`).
