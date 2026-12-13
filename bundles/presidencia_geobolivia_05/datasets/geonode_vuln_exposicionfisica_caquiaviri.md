---
type: "Dataset"
title: "vuln_exposicionfisica_caquiaviri"
description: "Capa vectorial geonode:vuln_exposicionfisica_caquiaviri de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/metadata.json"
    title: "Metadatos de geonode:vuln_exposicionfisica_caquiaviri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vuln_exposicionfisica_caquiaviri"
    alt_label:
      - "geonode:vuln_exposicionfisica_caquiaviri"
      - "geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2081885
      sha256: "26239aa7ff6a1d72ce563192316ab31e1fe452ab66f14b0d071162d18d2a7241"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11532829
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1935835
      sha256: "868d6bd67de0fea7d1e8cb8a5c39358391bdf3d4c5aa8ae3a8a6334bc62da44c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.191354, -17.305654, -68.467622, -16.804588]
---

# vuln_exposicionfisica_caquiaviri

Capa vectorial geonode:vuln_exposicionfisica_caquiaviri de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:vuln_exposicionfisica_caquiaviri`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20138
- **Extensión WGS84:** `[-69.191354, -17.305654, -68.467622, -16.804588]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_vuln_exposicionfisica_caquiaviri`).
[^metadata]: Metadatos de geonode:vuln_exposicionfisica_caquiaviri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_vuln_exposicionfisica_caquiaviri/datapackage.json`).
