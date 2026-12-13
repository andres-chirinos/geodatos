---
type: "Dataset"
title: "vuln_exposicionfisica_corocoro"
description: "Capa vectorial geonode:vuln_exposicionfisica_corocoro de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/metadata.json"
    title: "Metadatos de geonode:vuln_exposicionfisica_corocoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vuln_exposicionfisica_corocoro"
    alt_label:
      - "geonode:vuln_exposicionfisica_corocoro"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1076906
      sha256: "95d8043ec62322136e394087eec7e7eb69cc530d19f9617a6b2fbf87c2a68054"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5640220
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 718470
      sha256: "75e288f6370b7787d090f6d1f5b366c2da032d5e7ef0563f11dc2ac306258a1c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.745052, -17.352645, -68.088512, -17.009277]
---

# vuln_exposicionfisica_corocoro

Capa vectorial geonode:vuln_exposicionfisica_corocoro de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:vuln_exposicionfisica_corocoro`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9301
- **Extensión WGS84:** `[-68.745052, -17.352645, -68.088512, -17.009277]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_corocoro`).
[^metadata]: Metadatos de geonode:vuln_exposicionfisica_corocoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_corocoro/datapackage.json`).
